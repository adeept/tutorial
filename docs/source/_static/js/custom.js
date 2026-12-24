/* ==========================================================================
   Adeept docs — site behaviour
   Vanilla JS on purpose: no jQuery, no external library, nothing to break when
   the theme is updated.

   Everything brand-specific lives in the CONFIG block below.
   ========================================================================== */

(function () {
    'use strict';

    /* ----------------------------------------------------------------------
       CONFIG — edit these, nothing else needs touching
       ---------------------------------------------------------------------- */
    var CONFIG = {
        siteUrl: 'https://docs.adeept.com/en/latest/',
        supportEmail: 'support@adeept.com',
        copyrightHolder: 'Adeept.com All Rights Reserved',
        copyrightStartYear: 2014,

        nav: [
            { label: 'Home', href: 'https://docs.adeept.com/en/latest/' },
            {
                label: 'Store', href: '#', items: [
                    { label: 'Official Store', href: 'https://www.adeept.com/' },
                    { label: 'Amazon', href: 'https://www.adeept.com/' },
                    { label: 'AliExpress', href: 'https://adeept.aliexpress.com/' }
                ]
            },
            { label: 'Tutorial', href: 'https://docs.adeept.com/en/latest/about-adeept/tutorial.html' },
            { label: 'Support', href: 'https://docs.adeept.com/en/latest/about-adeept/support.html' },
            { label: 'Contact', href: 'https://docs.adeept.com/en/latest/about-adeept/contact.html' },
            { label: 'About', href: 'https://docs.adeept.com/en/latest/about-adeept/about.html' }
        ],

        controls: [
            { href: 'https://docs.adeept.com/en/latest/about-adeept/tutorial.html', icon: 'fa-download', tooltip: 'Download materials' },
            { href: 'https://www.adeept.com/', icon: 'fa-globe', tooltip: 'Adeept website' },
            { href: 'mailto:support@adeept.com', icon: 'fa-envelope', tooltip: 'Technical support' },
            { href: 'https://www.youtube.com/@Adeept', icon: 'fa-youtube-play', tooltip: 'YouTube' }
        ],

        notice: {
            title: 'Announcement',
            icon: '', // empty = _static/images/adeept_favicon.png
            html: '<p><strong>This online documentation is being improved.</strong></p>' +
                '<p>If something looks wrong, please check the PDF in the download package first — ' +
                'it is the version your kit shipped with. Feedback is welcome.</p>' +
                '<p>This site can be translated by your browser: open the translation item near ' +
                'the address bar, or right-click the page. Automatic translation may be ' +
                'imprecise; refer to the English text or contact support when in doubt.</p>'
        }
    };

    var FONT_AWESOME =
        'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css';

    /* ----------------------------------------------------------------------
       helpers
       ---------------------------------------------------------------------- */
    function el(tag, attrs, html) {
        var node = document.createElement(tag);
        if (attrs) {
            Object.keys(attrs).forEach(function (k) {
                node.setAttribute(k, attrs[k]);
            });
        }
        if (html !== undefined) node.innerHTML = html;
        return node;
    }

    function addFontAwesome() {
        if (document.querySelector('link[href="' + FONT_AWESOME + '"]')) return;
        document.head.appendChild(el('link', { rel: 'stylesheet', href: FONT_AWESOME }));
    }

    function isExternal(href) {
        return /^https?:/i.test(href) && href.indexOf(location.host) === -1;
    }

    /* ----------------------------------------------------------------------
       1. top navigation bar
       ---------------------------------------------------------------------- */
    function buildNavMarkup() {
        var items = CONFIG.nav.map(function (item) {
            var label = '<a href="' + item.href + '" class="dropBtn"' +
                (isExternal(item.href) ? ' target="_blank" rel="noopener"' : '') + '>' +
                item.label + '</a>';

            if (!item.items || !item.items.length) {
                return '<li><div class="navDropDown">' + label + '</div></li>';
            }

            var sub = item.items.map(function (s) {
                return '<a href="' + s.href + '"' +
                    (isExternal(s.href) ? ' target="_blank" rel="noopener"' : '') + '>' +
                    s.label + '</a>';
            }).join('');

            return '<li><div class="navDropDown has-dropdown">' + label +
                '<div class="dropDownContent">' + sub + '</div></div></li>';
        }).join('');

        return '<div class="nav_fn"><ul>' +
            '<li class="nav-side-toggle"><div class="nav-side-btn" role="button" ' +
            'aria-label="Toggle navigation"><i class="fa fa-bars"></i></div></li>' +
            items + '</ul></div>';
    }

    function setNavBar() {
        var host = document.getElementById('navContent');
        if (!host) return;
        host.innerHTML = buildNavMarkup();

        var toggle = host.querySelector('.nav-side-btn');
        if (toggle) {
            toggle.addEventListener('click', function () {
                // the theme owns the sidebar; drive its own control
                var themeToggle = document.querySelector('.wy-nav-top .fa-bars');
                if (themeToggle) themeToggle.parentNode.click();
            });
        }
    }

    /* the bar spans the article column, not the whole window */
    function updateNavBarLayout() {
        var bar = document.querySelector('.nav_fn');
        if (!bar) return;

        if (window.innerWidth < 752) {
            bar.style.left = '0px';
            bar.style.width = '100%';
            return;
        }

        var content = document.querySelector('.wy-nav-content');
        if (!content) return;
        var rect = content.getBoundingClientRect();
        bar.style.left = rect.left + 'px';
        bar.style.width = rect.width + 'px';
    }

    /* ----------------------------------------------------------------------
       2. breadcrumb slot + footer
       ---------------------------------------------------------------------- */
    function fillPageChrome() {
        var help = 'Need help? Contact <a href="mailto:' + CONFIG.supportEmail + '">' +
            CONFIG.supportEmail + '</a>';

        var slot = document.getElementById('pageHeaderContent');
        if (slot) slot.innerHTML = help;

        var footer = document.getElementById('footer_content');
        if (footer) {
            var year = new Date().getFullYear();
            footer.innerHTML =
                '<div style="border-top:1px solid #e3e8ee; padding-top:10px;">' +
                '<span style="float:left;">&copy; ' + CONFIG.copyrightStartYear + ' - ' + year +
                ', ' + CONFIG.copyrightHolder + '</span>' +
                '<span style="float:right;">' + help + '</span>' +
                '<div style="clear:both;"></div></div>';
        }
    }

    /* ----------------------------------------------------------------------
       3. copy buttons on code blocks
       ---------------------------------------------------------------------- */
    function addCopyButtons() {
        addFontAwesome();
        var blocks = document.querySelectorAll('div[class^="highlight-"]');
        Array.prototype.forEach.call(blocks, function (block) {
            var pre = block.querySelector('pre');
            if (!pre) return;

            block.style.position = 'relative';
            var btn = el('button', {
                'class': 'copy-button',
                title: 'Copy to clipboard',
                type: 'button'
            }, '<i class="fa fa-copy"></i>');

            btn.style.position = 'absolute';
            btn.style.top = '5px';
            btn.style.right = '10px';
            btn.addEventListener('click', function () {
                var clone = pre.cloneNode(true);
                Array.prototype.forEach.call(
                    clone.querySelectorAll('.linenos, .lineno, .ln'),
                    function (n) { n.remove(); }
                );
                var text = clone.innerText;
                var done = function () {
                    btn.innerHTML = '<i class="fa fa-check"></i>';
                    setTimeout(function () { btn.innerHTML = '<i class="fa fa-copy"></i>'; }, 600);
                };
                if (navigator.clipboard && navigator.clipboard.writeText) {
                    navigator.clipboard.writeText(text).then(done, done);
                } else {
                    var ta = el('textarea');
                    ta.value = text;
                    document.body.appendChild(ta);
                    ta.select();
                    try { document.execCommand('copy'); } catch (e) { /* ignore */ }
                    document.body.removeChild(ta);
                    done();
                }
            });
            block.appendChild(btn);
        });
    }

    /* ----------------------------------------------------------------------
       4. click a product photo to see it full size
       ---------------------------------------------------------------------- */
    function addImageZoom() {
        var images = document.querySelectorAll('.product-table img.product-image');
        if (!images.length) return;

        var overlay = el('div', { id: 'ad-img-overlay' });
        var big = el('img', { alt: '' });
        overlay.appendChild(big);
        document.body.appendChild(overlay);

        function close() {
            overlay.classList.remove('open');
            big.removeAttribute('src');
        }

        overlay.addEventListener('click', close);
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') close();
        });

        Array.prototype.forEach.call(images, function (img) {
            img.style.cursor = 'zoom-in';
            img.addEventListener('click', function () {
                big.src = img.getAttribute('src');
                overlay.classList.add('open');
            });
        });
    }

    /* ----------------------------------------------------------------------
       5. floating round controls
       ---------------------------------------------------------------------- */
    function addControls() {
        var box = el('div', { class: 'rtd-controls' });
        CONFIG.controls.forEach(function (c) {
            var a = el('a', {
                class: 'control-btn',
                href: c.href,
                target: isExternal(c.href) ? '_blank' : '_self',
                rel: 'noopener',
                'aria-label': c.tooltip
            }, '<i class="fa ' + c.icon + '"></i>');
            a.appendChild(el('span', { class: 'tooltip' }, c.tooltip));
            box.appendChild(a);
        });
        document.body.appendChild(box);
    }

    /* ----------------------------------------------------------------------
       6. announcement panel (Alt+K)
       ---------------------------------------------------------------------- */
    function addNoticePanel() {
        if (!CONFIG.notice) return;

        var panel = el('div', { id: 'doc-notice' });
        // Resolve the site root from this stylesheet's own href so the icon works
        // at any page depth without touching the template.
        var cssLink = document.querySelector('link[href*="_static/css/custom.css"]');
        var root = cssLink ? cssLink.getAttribute('href').split('_static/')[0] : '';
        var iconSrc = root + '_static/images/adeept_favicon.png';
        if (CONFIG.notice.icon) iconSrc = CONFIG.notice.icon;
        panel.innerHTML =
            '<div class="doc-notice-toggle" role="button" aria-label="Announcement">' +
            '<i class="fa fa-bullhorn"></i></div>' +
            '<div class="doc-notice-panel">' +
            '<div class="doc-notice-header">' +
            '<img src="' + iconSrc + '" alt="">' +
            '<span>' + CONFIG.notice.title + '</span>' +
            '<span class="doc-notice-close" role="button" aria-label="Close">' +
            '<i class="fa fa-times"></i></span></div>' +
            '<div class="doc-notice-body">' + CONFIG.notice.html + '</div>' +
            '<div class="doc-notice-hint">Tip: press <kbd>Alt</kbd> + <kbd>K</kbd> ' +
            'to show / hide this panel.</div></div>';

        document.body.appendChild(panel);

        function open() { panel.classList.add('open'); }
        function close() { panel.classList.remove('open'); }
        function toggle() { panel.classList.contains('open') ? close() : open(); }

        panel.querySelector('.doc-notice-toggle').addEventListener('click', open);
        panel.querySelector('.doc-notice-close').addEventListener('click', close);

        document.addEventListener('click', function (e) {
            if (!panel.contains(e.target)) close();
        });

        document.addEventListener('keydown', function (e) {
            if (e.altKey && (e.key === 'k' || e.key === 'K')) {
                e.preventDefault();
                toggle();
            }
            if (e.key === 'Escape') close();
        });
    }

    /* ----------------------------------------------------------------------
       boot
       ---------------------------------------------------------------------- */
    function boot() {
        addFontAwesome();
        setNavBar();
        updateNavBarLayout();
        fillPageChrome();
        addCopyButtons();
        addImageZoom();
        addControls();
        addNoticePanel();
        updateNavBarLayout();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', boot);
    } else {
        boot();
    }

    window.addEventListener('load', updateNavBarLayout);
    window.addEventListener('resize', updateNavBarLayout);
})();
