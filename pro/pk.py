
from flask import Blueprint, request, jsonify, g
import os
import secrets
import time
import threading

from .judger import judge_submission


import hmac
import hashlib
import base64
import json
# ⚠️ 注意：这个密钥必须和你在 app.py 以及 workspace.html 中设置的 SECURE_KEY 完全一模一样！
SECURE_KEY = "Your_Super_Secret_Key_123456"



pk_bp = Blueprint('pk', __name__, url_prefix='/api/pk')

pk_rooms = {}
rooms_lock = threading.Lock()

PK_DURATION_SECONDS = 45 * 60
MODE_DUEL = 'duel'
MODE_RANK = 'rank'

def problem_exists(pid):
    if not pid:
        return False
    problems_dir = os.path.join(os.path.dirname(__file__), 'problems')
    config_path = os.path.join(problems_dir, str(pid), 'config.json')
    return os.path.exists(config_path)

def make_room_code():
    room_code = secrets.token_urlsafe(6)
    while room_code in pk_rooms:
        room_code = secrets.token_urlsafe(6)
    return room_code

def player_view(user):
    return {
        'id': user.id,
        'username': user.username,
        'display_name': user.display_name,
        'avatar_url': user.display_avatar,
        'status': 'pending',
        'submit_count': 0,
        'last_result': None,
        'ac_problems': [], # 【核心变更】用于记录已 AC 的题号集合
        'last_ac_elapsed': None, # 最后一题 AC 的耗时
    }



def add_event(room, event_type, message, payload=None):
    event = {
        'id': room['next_event_id'],
        'type': event_type,
        'message': message,
        'created_at': time.time(),
        'payload': payload or {},
    }
    room['next_event_id'] += 1
    room['events'].append(event)
    if len(room['events']) > 120:
        room['events'] = room['events'][-120:]
    return event # <--- 必须加上这一行！




def compute_ranking(room):
    players = list(room['players'])
    total_probs = len(room['pids'])
    
    def key_fn(p):
        solved = len(p['ac_problems'])
        # 【算分规则】已解决题目多者靠前；同样数目下，耗时少者靠前；再看提交次数
        elapsed = p['last_ac_elapsed'] if p['last_ac_elapsed'] is not None else float('inf')
        return (-solved, elapsed, p['submit_count'], p['username'])
        
    players.sort(key=key_fn)
    ranking = []
    for idx, p in enumerate(players, start=1):
        ranking.append({
            'rank': idx,
            'id': p['id'],
            'username': p['username'],
            'display_name': p.get('display_name') or p['username'],
            'avatar_url': p.get('avatar_url'),
            'status': p['status'],
            'ac_count': len(p['ac_problems']),
            'total_probs': total_probs,
            'ac_elapsed': p['last_ac_elapsed'],
            'submit_count': p['submit_count'],
        })
    return ranking




def maybe_finish_room(room):
    if room['status'] != 'ongoing':
        return
    now = time.time()
    elapsed = now - room['started_at']
    total_probs = len(room['pids'])

    # 1. 检查时间到期
    if elapsed >= PK_DURATION_SECONDS:
        room['status'] = 'finished'
        room['ended_at'] = now
        room['ranking'] = compute_ranking(room) # 确保排名是最新的
        add_event(room, 'finished', '比赛时间结束。', {'ranking': room['ranking']})
        return

    # 检查是否所有人都完成了所有题目
    all_finished = all(len(p['ac_problems']) == total_probs for p in room['players'])

    # 2. 检查对战模式 (Duel)
    if room['mode'] == MODE_DUEL:
        finishers = [p for p in room['players'] if len(p['ac_problems']) == total_probs]
        if finishers:
            leader = min(finishers, key=lambda x: x['last_ac_elapsed'])
            room['winner'] = leader['id']
            room['ranking'] = compute_ranking(room)
            
            if not room.get('duel_lead_announced'):
                room['duel_lead_announced'] = True
                leader_name = leader.get('display_name') or leader.get('username')
                add_event(room, 'duel_lead', f"🏆 {leader_name} 率先完成了所有题目！", {
                    'leader_id': leader['id'],
                    'ranking': room['ranking'],
                })
            
            if all_finished:
                room['status'] = 'finished'
                room['ended_at'] = now
                room['ranking'] = compute_ranking(room)
                add_event(room, 'finished', '对战结束，双方均已完赛。', {'ranking': room['ranking']})
        return

    # 3. 检查排位模式 (Rank)
    if all_finished:
        room['status'] = 'finished'
        room['ended_at'] = now
        room['ranking'] = compute_ranking(room)
        add_event(room, 'finished', '多人排位结束，所有选手均已完赛。', {'ranking': room['ranking']})





def room_safe_info(room):
    elapsed = 0
    if room['started_at']:
        end_ref = room['ended_at'] if room['ended_at'] else time.time()
        elapsed = max(0, end_ref - room['started_at'])
    return {
        'room_code': room['room_code'],
        'pids': room['pids'],
        'pid': room['pids'][0], # 兼容单题逻辑
        'mode': room['mode'],
        'lang_limit': room.get('lang_limit', 'any'),
        'max_players': room['max_players'],
        'status': room['status'],
        'players': [{
            'id': p['id'],
            'username': p['username'],
            'display_name': p.get('display_name'),
            'avatar_url': p.get('avatar_url'),
            'status': p['status'],
            'submit_count': p['submit_count'],
            'ac_problems': p['ac_problems'],
            'last_ac_elapsed': p['last_ac_elapsed']
        } for p in room['players']],
        'player_count': len(room['players']),
        'started_at': room['started_at'],
        'ended_at': room['ended_at'],
        'elapsed_time': elapsed,
        'remaining_time': max(0, PK_DURATION_SECONDS - elapsed) if room['status'] == 'ongoing' else 0,
        'winner': room.get('winner'),
        'ranking': room.get('ranking', []),
    }

@pk_bp.route('/create', methods=['POST'])
def create_pk_room():
    if not g.user:
        return jsonify({'success': False, 'error': '需要登录'}), 401
    data = request.get_json(silent=True) or {}
    pids = data.get('pids', [])
    mode = data.get('mode', MODE_DUEL)
    max_players = int(data.get('max_players', 4))
    lang_limit = data.get('lang_limit', 'any')

    if not pids or not isinstance(pids, list):
        return jsonify({'success': False, 'error': '请至少选择一道题目'}), 400
    for pid in pids:
        if not problem_exists(pid):
            return jsonify({'success': False, 'error': f'题目 {pid} 不存在'}), 400

    with rooms_lock:
        room_code = make_room_code()
        room = {
            'room_code': room_code,
            'pids': pids,
            'mode': mode,
            'lang_limit': lang_limit,
            'max_players': 2 if mode == MODE_DUEL else max_players,
            'players': [player_view(g.user)],
            'status': 'waiting',
            'created_at': time.time(),
            'started_at': None,
            'ended_at': None,
            'next_event_id': 1,
            'events': [],
            'ranking': [],
        }
        pk_rooms[room_code] = room
        add_event(room, 'system', f"{g.user.username} 创建了对战房间({len(pids)}题)。")
    return jsonify({'success': True, 'room_code': room_code, 'room': room_safe_info(room)})

@pk_bp.route('/join', methods=['POST'])
def join_pk_room():
    if not g.user: return jsonify({'success': False, 'error': '需要登录'}), 401
    room_code = (request.get_json(silent=True) or {}).get('room_code')
    with rooms_lock:
        room = pk_rooms.get(room_code)
        if not room or room['status'] != 'waiting':
            return jsonify({'success': False, 'error': '房间无效或已开赛'}), 404
        if len(room['players']) >= room['max_players']:
            return jsonify({'success': False, 'error': '房间已满'}), 403
        room['players'].append(player_view(g.user))
        add_event(room, 'join', f"{g.user.username} 加入了房间。")
        if len(room['players']) == room['max_players']:
            room['status'] = 'ongoing'
            room['started_at'] = time.time()
            add_event(room, 'start', '比赛开始，计时启动。')
    return jsonify({'success': True, 'room_code': room_code, 'room': room_safe_info(room)})

@pk_bp.route('/state/<room_code>', methods=['GET'])


# def get_pk_state(room_code):
#     with rooms_lock:
#         room = pk_rooms.get(room_code)
#         if not room: return jsonify({'success': False, 'error': '房间不存在'}), 404
#         maybe_finish_room(room)
#         last_id = request.args.get('last_event_id', default=0, type=int)
#         new_events = [e for e in room['events'] if e['id'] > last_id]
#         return jsonify({'success': True, 'room': room_safe_info(room), 'events': new_events})

def get_pk_state(room_code):
    with rooms_lock:
        room = pk_rooms.get(room_code)
        if not room: return jsonify({'success': False, 'error': '房间不存在'}), 404
        
        # 在同步状态前，先检查比赛是否该结束了
        maybe_finish_room(room)
        
        # 获取前端上次处理到的事件 ID
        last_id = request.args.get('last_event_id', default=0, type=int)
        
        # ⚡️ 核心：筛选出所有 ID 大于 last_id 的新事件
        new_events = [e for e in room['events'] if e['id'] > last_id]
        
        return jsonify({
            'success': True, 
            'room': room_safe_info(room), 
            'events': new_events # <--- 将新事件发送给所有轮询的用户
        })



@pk_bp.route('/submit', methods=['POST'])





        
#         maybe_finish_room(room)
#     return jsonify({'success': True, 'result': result, 'room': room_safe_info(room)})

# def submit_pk_code():
#     if not g.user: return jsonify({'success': False, 'error': '需要登录'}), 401
    
#     # ==========================================
#     # 🛡️ 安全防御层 (必须保留)
#     # ==========================================
#     secure_data = request.get_json(silent=True) or {}
#     payload_enc = secure_data.get('payload')
#     ts = secure_data.get('ts')
#     sign = secure_data.get('sign')

#     if not payload_enc or not ts or not sign:
#         return jsonify({'success': False, 'error': '安全校验参数缺失'}), 400

#     # 防重放校验 (30秒有效期)
#     try:
#         if abs(int(time.time()) - int(ts)) > 30:
#             return jsonify({'success': False, 'error': '请求已过期，请刷新页面'}), 400
#     except ValueError:
#         return jsonify({'success': False, 'error': '非法时间戳'}), 400

#     # HMAC-SHA256 签名验证
#     sign_message = (payload_enc + ts + SECURE_KEY).encode('utf-8')
#     expected_sign = hmac.new(SECURE_KEY.encode('utf-8'), sign_message, hashlib.sha256).hexdigest()
    
#     if not hmac.compare_digest(expected_sign, sign):
#         return jsonify({'success': False, 'error': '签名校验失败，禁止提交'}), 403

#     # Base64 解密 Payload
#     try:
#         decoded_json = base64.b64decode(payload_enc).decode('utf-8')
#         data = json.loads(decoded_json)
#     except Exception as e:
#         return jsonify({'success': False, 'error': '数据解密失败'}), 400

#     # ==========================================
#     # 🔓 业务逻辑层 (完全还原至原始版本)
#     # ==========================================
#     room_code = data.get('room_code')
#     lang = data.get('lang')
#     code = data.get('code')
#     target_pid = data.get('pid')

#     new_event = None # 初始化

#     with rooms_lock:
#         room = pk_rooms.get(room_code)
#         if not room or room['status'] != 'ongoing':
#             return jsonify({'success': False, 'error': '比赛未在进行中'}), 403
#         if target_pid not in room['pids']:
#             return jsonify({'success': False, 'error': '该题目不在本场对战中'}), 400
        
#         limit = room.get('lang_limit', 'any')
#         if limit != 'any' and lang != limit:
#             return jsonify({'success': False, 'error': f'本场限定语言为 {limit}'}), 400

#     # 调用判题机
#     result = judge_submission(target_pid, lang, code, user_id=g.user.id)

#     with rooms_lock:
#         room = pk_rooms.get(room_code)
#         if not room: return jsonify({'success': False, 'error': '房间已失效'}), 404
        
#         player = next((p for p in room['players'] if p['id'] == g.user.id), None)
#         if player:
#             player['submit_count'] += 1
#             player['status'] = result.get('status', 'SE')
#             player['last_result'] = result
            
#             # 【还原：原版多题 AC 处理逻辑】
#             if result.get('status') == 'AC' and target_pid not in player['ac_problems']:
#                 player['ac_problems'].append(target_pid)
#                 now = time.time()
#                 elapsed_sec = round(now - room['started_at'], 6)
#                 player['last_ac_elapsed'] = elapsed_sec
                
#                 total_probs = len(room['pids'])
#                 ac_count = len(player['ac_problems'])
#                 current_ranking = compute_ranking(room)
                
#                 # 还原原始文案格式
#                 name = player.get('display_name') or player.get('username')
#                 msg = f"⚡ {name} AC 了 {target_pid} ({ac_count}/{total_probs})"
#                 if ac_count == total_probs:
#                     msg = f"🌟 {name} AC 了 {target_pid}，并完成了所有题目！({ac_count}/{total_probs})"
                    
#                 # add_event(room, 'ac', msg, {
#                 #     'user_id': player['id'], 
#                 #     'ranking': current_ranking
#                 # })
#                 # 【修改这里】：接收 add_event 返回的事件对象
#                 # 注意：你需要修改 add_event 函数，让它 return 那个 event 字典
#                 new_event = add_event(room, 'ac', msg, {
#                     'user_id': player['id'], 
#                     'ranking': current_ranking
#                 })
        
#         maybe_finish_room(room)
        
#     # return jsonify({'success': True, 'result': result, 'room': room_safe_info(room)})
#     # 【关键修改】：在返回结果中加入 'event': new_event
#     return jsonify({
#         'success': True, 
#         'result': result, 
#         'room': room_safe_info(room),
#         'event': new_event # <--- 把这次 AC 产生的事件直接发给前端
#     })



def submit_pk_code():
    if not g.user: return jsonify({'success': False, 'error': '需要登录'}), 401
    
    # ==========================================
    # 🛡️ 安全防御层
    # ==========================================
    secure_data = request.get_json(silent=True) or {}
    payload_enc = secure_data.get('payload')
    ts = secure_data.get('ts')
    sign = secure_data.get('sign')

    if not payload_enc or not ts or not sign:
        return jsonify({'success': False, 'error': '安全校验参数缺失'}), 400

    try:
        if abs(int(time.time()) - int(ts)) > 30:
            return jsonify({'success': False, 'error': '请求已过期，请刷新页面'}), 400
    except ValueError:
        return jsonify({'success': False, 'error': '非法时间戳'}), 400

    sign_message = (payload_enc + ts + SECURE_KEY).encode('utf-8')
    expected_sign = hmac.new(SECURE_KEY.encode('utf-8'), sign_message, hashlib.sha256).hexdigest()
    
    if not hmac.compare_digest(expected_sign, sign):
        return jsonify({'success': False, 'error': '签名校验失败，禁止提交'}), 403

    try:
        decoded_json = base64.b64decode(payload_enc).decode('utf-8')
        data = json.loads(decoded_json)
    except Exception as e:
        return jsonify({'success': False, 'error': '数据解密失败'}), 400

    # ==========================================
    # 🔓 业务逻辑层
    # ==========================================
    room_code = data.get('room_code')
    lang = data.get('lang')
    code = data.get('code')
    target_pid = data.get('pid')

    new_event = None 

    with rooms_lock:
        room = pk_rooms.get(room_code)
        if not room or room['status'] != 'ongoing':
            return jsonify({'success': False, 'error': '比赛未在进行中'}), 403
        if target_pid not in room['pids']:
            return jsonify({'success': False, 'error': '该题目不在本场对战中'}), 400
        
        limit = room.get('lang_limit', 'any')
        if limit != 'any' and lang != limit:
            return jsonify({'success': False, 'error': f'本场限定语言为 {limit}'}), 400

    # 调用判题机
    result = judge_submission(target_pid, lang, code, user_id=g.user.id)

    with rooms_lock:
        room = pk_rooms.get(room_code)
        if not room: return jsonify({'success': False, 'error': '房间已失效'}), 404
        
        player = next((p for p in room['players'] if p['id'] == g.user.id), None)
        if player:
            player['submit_count'] += 1
            player['status'] = result.get('status', 'SE')
            player['last_result'] = result
            
            # 1. 处理 AC 逻辑
            if result.get('status') == 'AC' and target_pid not in player['ac_problems']:
                player['ac_problems'].append(target_pid)
                now = time.time()
                elapsed_sec = round(now - room['started_at'], 6)
                player['last_ac_elapsed'] = elapsed_sec
                
                total_probs = len(room['pids'])
                ac_count = len(player['ac_problems'])
                
                # 关键：先计算排名，然后【更新到 room 字典中】
                room['ranking'] = compute_ranking(room) 
                
                name = player.get('display_name') or player.get('username')
                msg = f"⚡ {name} AC 了 {target_pid} ({ac_count}/{total_probs})"
                if ac_count == total_probs:
                    msg = f"🌟 {name} AC 了 {target_pid}，并完成了所有题目！({ac_count}/{total_probs})"
                    
                # 产生同步事件
                new_event = add_event(room, 'ac', msg, {
                    'user_id': player['id'], 
                    'ranking': room['ranking'] # 使用更新后的排名
                })
            else:
                # 2. 即使不是 AC，也更新全场排名（因为 submit_count 影响排名）
                room['ranking'] = compute_ranking(room)

        maybe_finish_room(room)
        
    return jsonify({
        'success': True, 
        'result': result, 
        'room': room_safe_info(room), # 此时 room_safe_info 拿到的是最新的 room['ranking']
        'event': new_event 
    })