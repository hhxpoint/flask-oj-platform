document.addEventListener('DOMContentLoaded', async function () {
    const root = document.getElementById('root');
    if (!root) {
        return;
    }

    const pageData = window.__PAGE_DATA__ || {};
    const rawHtml = String(pageData.page_html || '');

    if (!window.__SHELL_LOADED_ASSETS__) {
        window.__SHELL_LOADED_ASSETS__ = {
            css: new Set(),
            js: new Set(),
        };
    }

    const loadedAssets = window.__SHELL_LOADED_ASSETS__;

    function cleanupManagedNodes() {
        document.querySelectorAll('[data-shell-managed="1"]').forEach((el) => {
            el.remove();
        });
    }

    function absoluteHref(href) {
        try {
            return new URL(href, window.location.href).toString();
        } catch (_err) {
            return href;
        }
    }

    function injectStyles(doc) {
        const styles = Array.from(doc.querySelectorAll('style'));
        styles.forEach((styleEl) => {
            const cloned = document.createElement('style');
            cloned.setAttribute('data-shell-managed', '1');
            cloned.textContent = styleEl.textContent || '';
            document.head.appendChild(cloned);
        });

        const links = Array.from(doc.querySelectorAll('link[rel="stylesheet"]'));
        links.forEach((linkEl) => {
            const href = linkEl.getAttribute('href');
            if (!href) {
                return;
            }
            const abs = absoluteHref(href);
            if (loadedAssets.css.has(abs)) {
                return;
            }
            loadedAssets.css.add(abs);

            const cloned = document.createElement('link');
            cloned.setAttribute('data-shell-managed', '1');
            cloned.rel = 'stylesheet';
            cloned.href = href;
            document.head.appendChild(cloned);
        });
    }

    function applyTitleAndIcon(doc) {
        if (doc.title) {
            document.title = doc.title;
        }

        const icon = doc.querySelector('link[rel="icon"]');
        if (!icon) {
            return;
        }

        const href = icon.getAttribute('href');
        if (!href) {
            return;
        }

        let activeIcon = document.querySelector('head > link[rel="icon"][data-shell-main="1"]');
        if (!activeIcon) {
            activeIcon = document.createElement('link');
            activeIcon.rel = 'icon';
            activeIcon.setAttribute('data-shell-main', '1');
            document.head.appendChild(activeIcon);
        }
        activeIcon.href = href;
        const type = icon.getAttribute('type');
        if (type) {
            activeIcon.type = type;
        }
    }

    function extractBodyMarkup(doc) {
        const bodyClone = (doc.body || doc.documentElement).cloneNode(true);
        bodyClone.querySelectorAll('script').forEach((el) => el.remove());
        bodyClone.querySelectorAll('style').forEach((el) => el.remove());
        bodyClone.querySelectorAll('link[rel="stylesheet"]').forEach((el) => el.remove());
        return bodyClone.innerHTML || '';
    }

    function loadExternalScript(scriptEl) {
        return new Promise((resolve, reject) => {
            const src = scriptEl.getAttribute('src');
            if (!src) {
                resolve();
                return;
            }
            const abs = absoluteHref(src);
            if (loadedAssets.js.has(abs)) {
                resolve();
                return;
            }

            const node = document.createElement('script');
            node.setAttribute('data-shell-managed', '1');
            node.src = src;

            if (scriptEl.hasAttribute('crossorigin')) {
                node.setAttribute('crossorigin', scriptEl.getAttribute('crossorigin') || '');
            }
            if (scriptEl.hasAttribute('integrity')) {
                node.setAttribute('integrity', scriptEl.getAttribute('integrity') || '');
            }
            if (scriptEl.hasAttribute('referrerpolicy')) {
                node.setAttribute('referrerpolicy', scriptEl.getAttribute('referrerpolicy') || '');
            }

            node.onload = function () {
                loadedAssets.js.add(abs);
                resolve();
            };
            node.onerror = function () {
                reject(new Error('Failed to load script: ' + src));
            };

            document.body.appendChild(node);
        });
    }

    function runInlineScript(scriptEl) {
        const node = document.createElement('script');
        node.setAttribute('data-shell-managed', '1');
        node.text = scriptEl.textContent || '';
        document.body.appendChild(node);
    }

    async function executeScriptsInOrder(doc) {
        const scripts = Array.from(doc.querySelectorAll('script'));
        for (const scriptEl of scripts) {
            if (scriptEl.src) {
                await loadExternalScript(scriptEl);
            } else {
                runInlineScript(scriptEl);
            }
        }
    }

    async function renderPage() {
        if (!rawHtml.trim()) {
            root.innerHTML = '<div style="padding:20px;color:#f85149;">页面内容为空，请检查后端 page_html 注入。</div>';
            return;
        }

        const parser = new DOMParser();
        const doc = parser.parseFromString(rawHtml, 'text/html');

        cleanupManagedNodes();
        applyTitleAndIcon(doc);
        injectStyles(doc);
        root.innerHTML = extractBodyMarkup(doc);

        try {
            await executeScriptsInOrder(doc);
        } catch (err) {
            console.error(err);
            console.error('页面脚本执行失败: ', err && err.message ? err.message : err);
        }
    }

    await renderPage();
});