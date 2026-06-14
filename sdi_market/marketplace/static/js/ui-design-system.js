const uiThemeManager = (function() {
    const STORAGE_KEY = 'ui_design_system_settings';
    const DEFAULT_THEME = 'blue-mirror';

    const themes = [
        {
            id: 'arctic-neon-glass',
            label: 'Arctic Neon Glass UI',
            description: 'Bleu arctique, glow blanc, effet glace futuriste.',
            vars: {
                '--bg': '#081627',
                '--surface': 'rgba(28, 55, 99, 0.85)',
                '--surface-strong': 'rgba(255,255,255,0.08)',
                '--text': '#f8fcff',
                '--muted': 'rgba(255,255,255,0.72)',
                '--brand': '#8ee0ff',
                '--brand-soft': 'rgba(142, 224, 255, 0.16)',
                '--border': 'rgba(152, 202, 255, 0.21)',
                '--glow': 'rgba(236, 249, 255, 0.28)',
                '--navbar': 'rgba(12, 30, 58, 0.92)',
                '--sidebar': 'rgba(10, 23, 48, 0.86)',
                '--card': 'rgba(22, 44, 82, 0.90)',
                '--button': 'linear-gradient(135deg, #72dafe, #4a8fff)',
                '--background': 'radial-gradient(circle at top left, rgba(130, 216, 255, 0.14), transparent 35%), linear-gradient(180deg, #07101f 0%, #0f203c 100%)'
            }
        },
        {
            id: 'cyber-ice-fintech',
            label: 'Cyber Ice Fintech',
            description: 'Cyber blue, reflections, neon fintech style.',
            vars: {
                '--bg': '#050c1a',
                '--surface': 'rgba(9, 24, 46, 0.92)',
                '--surface-strong': 'rgba(255,255,255,0.06)',
                '--text': '#eef5ff',
                '--muted': 'rgba(207, 229, 255, 0.72)',
                '--brand': '#22d3ee',
                '--brand-soft': 'rgba(34, 211, 238, 0.16)',
                '--border': 'rgba(34, 211, 238, 0.16)',
                '--glow': 'rgba(34, 211, 238, 0.32)',
                '--navbar': 'rgba(5, 12, 26, 0.95)',
                '--sidebar': 'rgba(8, 18, 38, 0.88)',
                '--card': 'rgba(12, 29, 57, 0.92)',
                '--button': 'linear-gradient(135deg, #0ea5e9, #14b8a6)',
                '--background': 'radial-gradient(circle at top right, rgba(34, 211, 238, 0.18), transparent 28%), linear-gradient(180deg, #040a15 0%, #08172f 100%)'
            }
        },
        {
            id: 'white-blue-cyber',
            label: 'White & Blue Cyber Glassmorphism',
            description: 'Blanc lumineux, bleu électrique, verre transparent premium.',
            vars: {
                '--bg': '#eef7ff',
                '--surface': 'rgba(255,255,255,0.82)',
                '--surface-strong': 'rgba(255,255,255,0.95)',
                '--text': '#0f172a',
                '--muted': 'rgba(71, 85, 105, 0.78)',
                '--brand': '#2563eb',
                '--brand-soft': 'rgba(37, 99, 235, 0.14)',
                '--border': 'rgba(37, 99, 235, 0.16)',
                '--glow': 'rgba(59, 130, 246, 0.24)',
                '--navbar': 'rgba(255,255,255,0.82)',
                '--sidebar': 'rgba(244, 247, 255, 0.92)',
                '--card': 'rgba(255,255,255,0.78)',
                '--button': 'linear-gradient(135deg, #0ea5e9, #3b82f6)',
                '--background': 'radial-gradient(circle at top left, rgba(59, 130, 246, 0.14), transparent 30%), linear-gradient(180deg, #ffffff 0%, #e7f0ff 100%)'
            }
        },
        {
            id: 'blue-mirror',
            label: 'Blue Mirror UI',
            description: 'Bleu et blanc avec un effet miroir élégant sur le haut du site.',
            vars: {
                '--bg': '#eef4ff',
                '--surface': 'rgba(255,255,255,0.92)',
                '--surface-strong': 'rgba(255,255,255,0.98)',
                '--text': '#0f172a',
                '--muted': 'rgba(71, 85, 105, 0.66)',
                '--brand': '#1d4ed8',
                '--brand-soft': 'rgba(59, 130, 246, 0.16)',
                '--border': 'rgba(59, 130, 246, 0.18)',
                '--glow': 'rgba(59, 130, 246, 0.32)',
                '--navbar': 'rgba(255,255,255,0.95)',
                '--sidebar': 'rgba(245, 248, 255, 0.95)',
                '--card': 'rgba(255,255,255,0.92)',
                '--button': 'linear-gradient(135deg, #1d4ed8, #2563eb)',
                '--background': 'radial-gradient(circle at top left, rgba(37, 99, 235, 0.14), transparent 24%), linear-gradient(180deg, #f8fbff 0%, #e9efff 100%)',
                '--header-bg': 'linear-gradient(135deg, rgba(255,255,255,0.96) 0%, rgba(239,246,255,0.92) 45%, rgba(37, 99, 235, 0.16) 100%)',
                '--header-border': 'rgba(59, 130, 246, 0.2)'
            }
        },
        {
            id: 'quantum-fintech',
            label: 'Quantum Fintech Dashboard',
            description: 'Style IA futuriste, animations avancées, dashboard premium.',
            vars: {
                '--bg': '#08111f',
                '--surface': 'rgba(12, 18, 34, 0.94)',
                '--surface-strong': 'rgba(255,255,255,0.05)',
                '--text': '#e7f2ff',
                '--muted': 'rgba(199, 209, 230, 0.72)',
                '--brand': '#7c3aed',
                '--brand-soft': 'rgba(124, 58, 237, 0.16)',
                '--border': 'rgba(124, 58, 237, 0.18)',
                '--glow': 'rgba(124, 58, 237, 0.28)',
                '--navbar': 'rgba(7, 12, 26, 0.96)',
                '--sidebar': 'rgba(10, 16, 34, 0.92)',
                '--card': 'rgba(14, 20, 42, 0.94)',
                '--button': 'linear-gradient(135deg, #9333ea, #2563eb)',
                '--background': 'radial-gradient(circle at center, rgba(124, 58, 237, 0.18), transparent 24%), linear-gradient(180deg, #08111f 0%, #0f1a34 100%)'
            }
        },
        {
            id: 'neon-flow-banking',
            label: 'Neon Flow Banking UI',
            description: 'Lignes lumineuses animées, effets de circulation, glow dynamique.',
            vars: {
                '--bg': '#02040f',
                '--surface': 'rgba(10, 18, 38, 0.88)',
                '--surface-strong': 'rgba(255,255,255,0.06)',
                '--text': '#f8fafc',
                '--muted': 'rgba(203, 213, 225, 0.72)',
                '--brand': '#0ea5e9',
                '--brand-soft': 'rgba(14, 165, 233, 0.16)',
                '--border': 'rgba(14, 165, 233, 0.18)',
                '--glow': 'rgba(56, 189, 248, 0.36)',
                '--navbar': 'rgba(7, 11, 24, 0.94)',
                '--sidebar': 'rgba(10, 18, 38, 0.92)',
                '--card': 'rgba(8, 14, 32, 0.92)',
                '--button': 'linear-gradient(135deg, #22d3ee, #38bdf8)',
                '--background': 'radial-gradient(circle at top left, rgba(14, 165, 233, 0.16), transparent 25%), linear-gradient(180deg, #02040f 0%, #071028 100%)'
            }
        },
        {
            id: 'glassmorphism',
            label: 'Glassmorphism',
            description: 'Surfaces vitrées, flou et lueur douce.',
            vars: {
                '--bg': '#07101f',
                '--surface': 'rgba(255,255,255,0.12)',
                '--surface-strong': 'rgba(255,255,255,0.18)',
                '--text': '#f8fbff',
                '--muted': 'rgba(226, 232, 240, 0.72)',
                '--brand': '#7c3aed',
                '--brand-soft': 'rgba(124, 58, 237, 0.16)',
                '--border': 'rgba(255,255,255,0.22)',
                '--glow': 'rgba(124, 58, 237, 0.28)',
                '--navbar': 'rgba(10, 18, 40, 0.94)',
                '--sidebar': 'rgba(10, 18, 40, 0.82)',
                '--card': 'rgba(255,255,255,0.07)',
                '--button': 'linear-gradient(135deg, #8b5cf6, #22d3ee)',
                '--background': 'radial-gradient(circle at top left, rgba(124, 58, 237, 0.18), transparent 24%), linear-gradient(180deg, #040714 0%, #081327 100%)'
            }
        },
        {
            id: 'neumorphism',
            label: 'Neumorphism',
            description: 'Ombres douces et interface tactile raffinée.',
            vars: {
                '--bg': '#e8edf3',
                '--surface': '#f5f8ff',
                '--surface-strong': '#ffffff',
                '--text': '#1f2937',
                '--muted': '#64748b',
                '--brand': '#2563eb',
                '--brand-soft': 'rgba(37, 99, 235, 0.12)',
                '--border': 'rgba(148, 163, 184, 0.2)',
                '--glow': 'rgba(37, 99, 235, 0.14)',
                '--navbar': '#f8fafc',
                '--sidebar': '#eff6ff',
                '--card': '#ffffff',
                '--button': 'linear-gradient(135deg, #2563eb, #60a5fa)',
                '--background': 'radial-gradient(circle at top left, rgba(59, 130, 246, 0.1), transparent 22%), linear-gradient(180deg, #f8fbff 0%, #e2efff 100%)'
            }
        },
        {
            id: 'cyberpunk-ui',
            label: 'Cyberpunk UI',
            description: 'Néons magenta, cyan et reflets énergétiques.',
            vars: {
                '--bg': '#08101f',
                '--surface': 'rgba(16, 24, 56, 0.9)',
                '--surface-strong': 'rgba(255,255,255,0.05)',
                '--text': '#e8f1ff',
                '--muted': 'rgba(203, 213, 225, 0.72)',
                '--brand': '#ec4899',
                '--brand-soft': 'rgba(236, 72, 153, 0.18)',
                '--border': 'rgba(236, 72, 153, 0.24)',
                '--glow': 'rgba(34, 211, 238, 0.32)',
                '--navbar': 'rgba(8, 13, 34, 0.96)',
                '--sidebar': 'rgba(10, 18, 38, 0.92)',
                '--card': 'rgba(12, 20, 58, 0.94)',
                '--button': 'linear-gradient(135deg, #ec4899, #22d3ee)',
                '--background': 'radial-gradient(circle at top left, rgba(236, 72, 153, 0.18), transparent 22%), linear-gradient(180deg, #050712 0%, #0b1225 100%)'
            }
        },
        {
            id: 'dark-futuristic',
            label: 'Dark Futuristic UI',
            description: 'Interface sombre, élégante et très technologique.',
            vars: {
                '--bg': '#05060f',
                '--surface': 'rgba(15, 23, 42, 0.9)',
                '--surface-strong': 'rgba(255,255,255,0.05)',
                '--text': '#e2e8f0',
                '--muted': 'rgba(148, 163, 184, 0.7)',
                '--brand': '#7c3aed',
                '--brand-soft': 'rgba(124, 58, 237, 0.14)',
                '--border': 'rgba(59, 130, 246, 0.18)',
                '--glow': 'rgba(59, 130, 246, 0.32)',
                '--navbar': 'rgba(7, 11, 24, 0.96)',
                '--sidebar': 'rgba(10, 15, 28, 0.9)',
                '--card': 'rgba(12, 18, 36, 0.92)',
                '--button': 'linear-gradient(135deg, #7c3aed, #0ea5e9)',
                '--background': 'radial-gradient(circle at top right, rgba(59, 130, 246, 0.16), transparent 22%), linear-gradient(180deg, #02030b 0%, #081021 100%)'
            }
        },
        {
            id: 'ai-dashboard',
            label: 'AI Dashboard UI',
            description: 'Design IA premium, blocs nets et couleurs technologiques.',
            vars: {
                '--bg': '#07101f',
                '--surface': 'rgba(19, 40, 70, 0.92)',
                '--surface-strong': 'rgba(255,255,255,0.06)',
                '--text': '#e6f1ff',
                '--muted': 'rgba(148, 163, 184, 0.72)',
                '--brand': '#10b981',
                '--brand-soft': 'rgba(16, 185, 129, 0.16)',
                '--border': 'rgba(16, 185, 129, 0.18)',
                '--glow': 'rgba(16, 185, 129, 0.3)',
                '--navbar': 'rgba(8, 18, 38, 0.94)',
                '--sidebar': 'rgba(10, 18, 36, 0.88)',
                '--card': 'rgba(15, 36, 63, 0.94)',
                '--button': 'linear-gradient(135deg, #10b981, #14b8a6)',
                '--background': 'radial-gradient(circle at top left, rgba(16, 185, 129, 0.14), transparent 28%), linear-gradient(180deg, #05101c 0%, #0c1c34 100%)'
            }
        },
        {
            id: 'saas-modern',
            label: 'SaaS Modern UI',
            description: 'Interface claire, professionnelle et épurée.',
            vars: {
                '--bg': '#f8fafc',
                '--surface': '#ffffff',
                '--surface-strong': '#f1f5f9',
                '--text': '#0f172a',
                '--muted': '#64748b',
                '--brand': '#2563eb',
                '--brand-soft': 'rgba(37, 99, 235, 0.14)',
                '--border': 'rgba(148, 163, 184, 0.18)',
                '--glow': 'rgba(37, 99, 235, 0.18)',
                '--navbar': '#ffffff',
                '--sidebar': '#f8fafc',
                '--card': '#ffffff',
                '--button': 'linear-gradient(135deg, #2563eb, #60a5fa)',
                '--background': 'radial-gradient(circle at top left, rgba(59, 130, 246, 0.08), transparent 28%), linear-gradient(180deg, #ffffff 0%, #f8fafc 100%)'
            }
        },
        {
            id: 'minimal-clean',
            label: 'Minimal Clean UI',
            description: 'Design minimaliste, contrastes doux et structure transparente.',
            vars: {
                '--bg': '#fafbfc',
                '--surface': '#ffffff',
                '--surface-strong': '#f4f6f8',
                '--text': '#111827',
                '--muted': '#6b7280',
                '--brand': '#0f172a',
                '--brand-soft': 'rgba(15, 23, 42, 0.08)',
                '--border': 'rgba(15, 23, 42, 0.08)',
                '--glow': 'rgba(15, 23, 42, 0.12)',
                '--navbar': '#ffffff',
                '--sidebar': '#f8fafc',
                '--card': '#ffffff',
                '--button': 'linear-gradient(135deg, #111827, #4b5563)',
                '--background': 'radial-gradient(circle at top left, rgba(15, 23, 42, 0.08), transparent 25%), linear-gradient(180deg, #ffffff 0%, #f3f4f6 100%)'
            }
        },
        {
            id: 'interactive-3d',
            label: '3D Interactive UI',
            description: 'Effets 3D, ombres dynamiques et profondeur immersive.',
            bodyClass: 'theme-3d',
            vars: {
                '--bg': '#081627',
                '--surface': 'rgba(19, 37, 68, 0.92)',
                '--surface-strong': 'rgba(255,255,255,0.06)',
                '--text': '#e6f3ff',
                '--muted': 'rgba(203, 213, 225, 0.72)',
                '--brand': '#60a5fa',
                '--brand-soft': 'rgba(96, 165, 250, 0.16)',
                '--border': 'rgba(96, 165, 250, 0.22)',
                '--glow': 'rgba(56, 189, 248, 0.34)',
                '--navbar': 'rgba(7, 12, 28, 0.95)',
                '--sidebar': 'rgba(10, 16, 32, 0.9)',
                '--card': 'rgba(14, 33, 68, 0.94)',
                '--button': 'linear-gradient(135deg, #60a5fa, #22d3ee)',
                '--background': 'radial-gradient(circle at top right, rgba(56, 189, 248, 0.12), transparent 25%), linear-gradient(180deg, #06101d 0%, #0b1730 100%)'
            }
        },
        {
            id: 'holographic-ui',
            label: 'Holographic UI',
            description: 'Reflets irisés, néons et ambiance futuriste premium.',
            vars: {
                '--bg': '#090c1d',
                '--surface': 'rgba(20, 34, 67, 0.9)',
                '--surface-strong': 'rgba(255,255,255,0.06)',
                '--text': '#e9f2ff',
                '--muted': 'rgba(148, 163, 184, 0.72)',
                '--brand': '#c084fc',
                '--brand-soft': 'rgba(192, 132, 252, 0.18)',
                '--border': 'rgba(192, 132, 252, 0.18)',
                '--glow': 'rgba(96, 165, 250, 0.28)',
                '--navbar': 'rgba(8, 17, 38, 0.96)',
                '--sidebar': 'rgba(12, 24, 54, 0.92)',
                '--card': 'rgba(16, 30, 66, 0.94)',
                '--button': 'linear-gradient(135deg, #c084fc, #22d3ee)',
                '--background': 'radial-gradient(circle at top left, rgba(192, 132, 252, 0.16), transparent 22%), linear-gradient(180deg, #090c1d 0%, #11172f 100%)'
            }
        }
    ];

    let state = {
        activeTheme: DEFAULT_THEME,
        custom: {
            '--brand': '',
            '--glow': '',
            '--background': '',
            '--navbar': '',
            '--sidebar': '',
            '--card': '',
            '--button': ''
        }
    };

    const setCssVariable = (key, value) => {
        document.documentElement.style.setProperty(key, value, 'important');
    };
    const setThemeAttribute = themeId => document.documentElement.dataset.theme = themeId;

    const getCsrfToken = () => {
        const tokenInput = document.querySelector('[name=csrfmiddlewaretoken]');
        if (tokenInput) return tokenInput.value;
        const cookie = document.cookie.split('; ').find(row => row.startsWith('csrftoken='));
        return cookie ? decodeURIComponent(cookie.split('=')[1]) : '';
    };

    const saveToLocalStorage = () => {
        try {
            window.localStorage?.setItem(STORAGE_KEY, JSON.stringify({
                activeTheme: state.activeTheme,
                custom: state.custom
            }));
        } catch (error) {
            console.warn('Local storage unavailable:', error);
        }
    };

    const showStatusMessage = (message, type = 'info') => {
        const existing = document.querySelector('.ui-theme-status-message');
        if (existing) existing.remove();
        const container = document.createElement('div');
        container.className = `ui-theme-status-message ui-theme-status-${type}`;
        container.textContent = message;
        document.querySelector('.ui-theme-window')?.prepend(container);
        setTimeout(() => container.remove(), 5000);
    };

    const getStoredSettings = async () => {
        // Prioritize localStorage so user selections remain after page reloads,
        // even when server-side theme data is absent or inaccessible.
        try {
            const saved = window.localStorage?.getItem(STORAGE_KEY);
            if (saved) {
                return JSON.parse(saved);
            }
        } catch (error) {
            console.warn('Unable to load saved theme from localStorage:', error);
        }

        // Then try injected server data.
        if (window.initialThemeData) {
            return {
                activeTheme: window.initialThemeData.theme_name || DEFAULT_THEME,
                custom: window.initialThemeData.theme_settings || {}
            };
        }
        
        // Fallback to API call
        try {
            const response = await fetch('/api/theme/get/', {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCsrfToken()
                }
            });
            if (response.ok) {
                const data = await response.json();
                return {
                    activeTheme: data.theme_name || DEFAULT_THEME,
                    custom: data.theme_settings || {}
                };
            }
        } catch (error) {
            console.error('Error loading theme settings:', error);
        }

        return null;
    };

    const saveSettings = async () => {
        showStatusMessage('Application du thème en cours...', 'info');
        const isAuthenticated = Boolean(window.initialThemeData?.isAuthenticated);
        if (!isAuthenticated) {
            saveToLocalStorage();
            showStatusMessage('Thème appliqué localement pour utilisateur non connecté.', 'success');
            return true;
        }

        try {
            const response = await fetch('/api/theme/save/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCsrfToken()
                },
                body: JSON.stringify({
                    theme_name: state.activeTheme,
                    theme_settings: state.custom
                })
            });
            if (response.ok) {
                const result = await response.json();
                showStatusMessage(result.message || 'Effet appliqué au site.', 'success');
                saveToLocalStorage();
                return true;
            }
            const errorText = await response.text();
            console.error('Failed to save theme:', errorText);
            showStatusMessage('Impossible de sauvegarder le thème. Il est appliqué localement.', 'error');
            saveToLocalStorage();
            return false;
        } catch (error) {
            console.error('Error saving theme settings:', error);
            showStatusMessage('Erreur réseau : thème appliqué localement.', 'error');
            saveToLocalStorage();
            return false;
        }
    };

    const applyThemeVars = vars => {
        Object.entries(vars).forEach(([key, value]) => setCssVariable(key, value));
    };

    const mapThemeToDashboardVars = vars => {
        const mapped = {
            '--primary-blue': vars['--brand'] || '#2563eb',
            '--primary-dark': vars['--brand'] || '#1d4ed8',
            '--primary-light': vars['--brand-soft'] || 'rgba(37, 99, 235, 0.16)',
            '--cyan-accent': vars['--glow'] || '#22d3ee',
            '--bg-primary': vars['--bg'] || '#081627',
            '--bg-secondary': vars['--surface'] || 'rgba(28, 55, 99, 0.85)',
            '--bg-tertiary': vars['--surface-strong'] || 'rgba(255,255,255,0.08)',
            '--bg-quaternary': vars['--surface'] ? vars['--surface'].replace(/rgba\((\d+,\s*\d+,\s*\d+),\s*([0-9.]+)\)/, 'rgba($1, 0.6)') : 'rgba(255,255,255,0.6)',
            '--text-primary': vars['--text'] || '#f8fcff',
            '--text-secondary': vars['--muted'] || 'rgba(255,255,255,0.72)',
            '--text-tertiary': vars['--muted'] || 'rgba(255,255,255,0.72)',
            '--text-muted': vars['--muted'] || 'rgba(255,255,255,0.72)',
            '--border-color': vars['--border'] || 'rgba(152, 202, 255, 0.21)',
        };
        return mapped;
    };

    const applyState = () => {
        const theme = themes.find(t => t.id === state.activeTheme);
        let baseVars = {};

        if (theme) {
            baseVars = theme.vars;
            setThemeAttribute(state.activeTheme);
            setActiveCard(state.activeTheme);
            document.body.classList.remove('theme-3d');
            if (theme.bodyClass) {
                document.body.classList.add(theme.bodyClass);
            }
        } else {
            console.warn(`Theme '${state.activeTheme}' not found, applying custom stored values.`);
            baseVars = {
                '--bg': 'var(--bg)',
                '--surface': 'var(--surface)',
                '--surface-strong': 'var(--surface-strong)',
                '--text': 'var(--text)',
                '--muted': 'var(--muted)',
                '--brand': state.custom['--brand'] || '#1d4ed8',
                '--brand-soft': state.custom['--brand-soft'] || 'rgba(59, 130, 246, 0.16)',
                '--border': state.custom['--border'] || 'rgba(59, 130, 246, 0.18)',
                '--glow': state.custom['--glow'] || 'rgba(59, 130, 246, 0.32)',
                '--navbar': state.custom['--navbar'] || 'rgba(255,255,255,0.95)',
                '--sidebar': state.custom['--sidebar'] || 'rgba(245, 248, 255, 0.95)',
                '--card': state.custom['--card'] || 'rgba(255,255,255,0.92)',
                '--button': state.custom['--button'] || 'linear-gradient(135deg, #1d4ed8, #2563eb)',
                '--background': state.custom['--background'] || 'radial-gradient(circle at top left, rgba(37, 99, 235, 0.14), transparent 24%), linear-gradient(180deg, #f8fbff 0%, #e9efff 100%)'
            };
            setThemeAttribute('custom');
            setActiveCard('');
            document.body.classList.remove('theme-3d');
        }

        applyThemeVars(baseVars);
        const dashboardVars = mapThemeToDashboardVars(baseVars);
        applyThemeVars(dashboardVars);
        Object.entries(state.custom).forEach(([key, value]) => {
            if (value) setCssVariable(key, value);
        });
        updateCustomInputs();
    };

    const updateCustomInputs = () => {
        document.querySelectorAll('.ui-color-row input').forEach(input => {
            const name = input.dataset.colorVar;
            if (name && state.custom[name]) {
                input.value = state.custom[name];
            }
        });
    };

    const setActiveCard = themeId => {
        document.querySelectorAll('.ui-theme-card').forEach(card => {
            card.dataset.active = card.dataset.themeId === themeId ? 'true' : 'false';
        });
    };

    const initCards = () => {
        const cardsContainer = document.querySelector('.ui-theme-grid');
        if (!cardsContainer) return;
        cardsContainer.innerHTML = themes.map(theme => {
            return `
                <article class="ui-theme-card" data-theme-id="${theme.id}">
                    <div class="ui-theme-card-body">
                        <div>
                            <div class="ui-theme-card-title">${theme.label}</div>
                            <div class="ui-theme-card-meta">${theme.description}</div>
                        </div>
                        <div class="ui-theme-card-preview" style="background: ${theme.vars['--background']};"></div>
                        <div class="ui-theme-card-footer">
                            <button type="button" class="ui-theme-button" data-theme-button="${theme.id}">Appliquer</button>
                            <span class="ui-theme-status">${theme.id.replace(/[-_]/g, ' ')}</span>
                        </div>
                    </div>
                </article>
            `;
        }).join('');
    };

    const openModal = () => {
        const modal = document.getElementById('ui-design-system-modal');
        if (!modal) return;
        modal.classList.add('open');
        modal.setAttribute('aria-hidden', 'false');
        document.body.style.overflow = 'hidden';
    };

    const closeModal = () => {
        const modal = document.getElementById('ui-design-system-modal');
        if (!modal) return;
        modal.classList.remove('open');
        modal.setAttribute('aria-hidden', 'true');
        document.body.style.overflow = '';
    };

    const handleThemeSelect = async themeId => {
        state.activeTheme = themeId;
        const theme = themes.find(t => t.id === themeId);
        if (theme) {
            state.custom = { ...state.custom };
            applyState();
            await saveSettings();
        }
    };

    const resetTheme = async () => {
        state = {
            activeTheme: DEFAULT_THEME,
            custom: {
                '--brand': '',
                '--glow': '',
                '--background': '',
                '--navbar': '',
                '--sidebar': '',
                '--card': '',
                '--button': ''
            }
        };
        applyState();
        try {
            window.localStorage?.removeItem(STORAGE_KEY);
        } catch (error) {
            console.warn('Unable to remove theme from localStorage:', error);
        }
        await saveSettings();
    };

    const exportTheme = () => {
        const exportArea = document.getElementById('theme-import-export');
        if (!exportArea) return;
        exportArea.value = JSON.stringify({ theme_name: state.activeTheme, theme_settings: state.custom }, null, 2);
        showStatusMessage('Thème exporté dans la zone de texte.', 'success');
    };

    const importTheme = async () => {
        const importArea = document.getElementById('theme-import-export');
        if (!importArea) return;
        try {
            const parsed = JSON.parse(importArea.value);
            if (!parsed || !parsed.theme_name) {
                showStatusMessage('Données de thème invalides.', 'error');
                return;
            }
            state.activeTheme = parsed.theme_name;
            state.custom = { ...state.custom, ...(parsed.theme_settings || {}) };
            applyState();
            await saveSettings();
            showStatusMessage('Thème importé avec succès.', 'success');
        } catch (err) {
            console.error('Import theme error:', err);
            showStatusMessage('Erreur lors de l’import du thème.', 'error');
        }
    };

    const handleCustomChange = async (name, value) => {
        state.custom[name] = value;
        setCssVariable(name, value);
        await saveSettings();
    };

    const bindEvents = () => {
        document.body.addEventListener('click', async event => {
            const themeButton = event.target.closest('[data-theme-button]');
            if (themeButton) {
                const themeId = themeButton.dataset.themeButton;
                await handleThemeSelect(themeId);
                return;
            }

            if (event.target.matches('.ui-design-system-open') || event.target.closest('.ui-design-system-open')) {
                event.preventDefault();
                openModal();
                return;
            }

            if (event.target.matches('#ui-design-system-close')) {
                closeModal();
                return;
            }

            if (event.target.matches('#ui-design-system-back')) {
                window.history.back();
                return;
            }

            const modalOverlay = document.getElementById('ui-design-system-modal');
            if (modalOverlay && event.target === modalOverlay) {
                closeModal();
            }
        });

        document.querySelectorAll('.ui-color-row input').forEach(input => {
            input.addEventListener('input', async event => {
                const name = event.target.dataset.colorVar;
                const value = event.target.value;
                if (name) await handleCustomChange(name, value);
            });
        });

        const resetBtn = document.getElementById('theme-reset-btn');
        if (resetBtn) {
            resetBtn.addEventListener('click', async () => {
                await resetTheme();
            });
        }

        const exportBtn = document.getElementById('theme-export-btn');
        if (exportBtn) {
            exportBtn.addEventListener('click', exportTheme);
        }

        const importBtn = document.getElementById('theme-import-btn');
        if (importBtn) {
            importBtn.addEventListener('click', async () => {
                await importTheme();
            });
        }

        document.querySelectorAll('.ui-theme-card').forEach(card => {
            card.addEventListener('mouseenter', () => {
                card.style.transform = 'translateY(-2px)';
            });
            card.addEventListener('mouseleave', () => {
                card.style.transform = '';
            });
        });
    };

    const init = async () => {
        const stored = await getStoredSettings();
        if (stored && stored.activeTheme) {
            state = { ...state, ...stored, custom: { ...state.custom, ...(stored.custom || {}) } };
        } else {
            state.activeTheme = DEFAULT_THEME;
        }

        initCards();
        applyState();
        bindEvents();
    };

    // Allow external scripts to apply a preset by dispatching a CustomEvent 'sdi_apply_preset'
    // Example: window.dispatchEvent(new CustomEvent('sdi_apply_preset', { detail: { vars: { '--brand': '#2563eb', '--glow': '#00d4ff' } } }));
    window.addEventListener('sdi_apply_preset', async function (e) {
        try {
            const vars = (e && e.detail && e.detail.vars) || null;
            if (!vars) return;
            state.activeTheme = 'custom';
            state.custom = { ...state.custom, ...vars };
            applyState();
            // Try to persist via server API, fall back to localStorage
            try {
                await saveSettings();
            } catch (err) {
                saveToLocalStorage();
            }
        } catch (err) {
            console.error('Error handling sdi_apply_preset event', err);
        }
    });
    return { init, openModal, closeModal };
})();

document.addEventListener('DOMContentLoaded', async () => {
    await uiThemeManager.init();
});
