import os

base_path = r'c:\Users\PROBOOK 430 G2\Desktop\Kelvin_School_Project'

# --- 1. Update HTML files ---
files = ['index.html', 'about.html', 'projects.html', 'planner.html', 'contact.html']
for file in files:
    filepath = os.path.join(base_path, file)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if '<script>document.documentElement.setAttribute(' not in content:
        content = content.replace('</head>', "    <script>document.documentElement.setAttribute('data-theme', localStorage.getItem('theme') || 'dark');</script>\n</head>")
    
    header_old = """        <button class="mobile-menu-btn" aria-label="Toggle Menu">
            <span></span>
            <span></span>
            <span></span>
        </button>"""
    header_new = """        <div style="display: flex; align-items: center; gap: 1rem; z-index: 101;">
            <button id="themeToggle" class="theme-btn" aria-label="Toggle Theme">🌞</button>
            <button class="mobile-menu-btn" aria-label="Toggle Menu">
                <span></span>
                <span></span>
                <span></span>
            </button>
        </div>"""
    content = content.replace(header_old, header_new)
    
    if file == 'index.html':
        hero_old = """        <!-- Hero Section -->
        <section class="hero">
            <img src="Kelvin.jpeg" alt="Olowoyo Kehinde Kelvin" class="profile-img">
            <h1>We create amazing web experiences.</h1>
            <p>Hello, I am Olowoyo Kehinde Kelvin, a Software Engineering student at MIVA Open University building impactful and scalable web solutions.</p>
        </section>"""
        hero_new = """        <!-- Hero Section -->
        <section class="hero">
            <div class="hero-content">
                <h1>We create amazing web experiences.</h1>
                <p>Hello, I am Olowoyo Kehinde Kelvin, a Software Engineering student at MIVA Open University building impactful and scalable web solutions.</p>
            </div>
            <img src="Kelvin.jpeg" alt="Olowoyo Kehinde Kelvin" class="profile-img">
        </section>"""
        content = content.replace(hero_old, hero_new)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

# --- 2. Update style.css ---
css_path = os.path.join(base_path, 'style.css')
with open(css_path, 'r', encoding='utf-8') as f:
    css = f.read()

root_old = """:root {
  --bg-color: #0a0a0a;
  --text-main: #f5f5f5;
  --text-muted: #a3a3a3;
  --border-color: #2a2a2a;
  --accent: #ffffff;
}"""
root_new = """:root {
  --bg-color: #0a0a0a;
  --text-main: #f5f5f5;
  --text-muted: #a3a3a3;
  --border-color: #2a2a2a;
  --accent: #ffffff;
}

[data-theme="light"] {
  --bg-color: #ffffff;
  --text-main: #111111;
  --text-muted: #555555;
  --border-color: #dddddd;
  --accent: #000000;
}"""
css = css.replace(root_old, root_new)

mobile_menu_css_old = """.mobile-menu-btn {
  display: none;"""
mobile_menu_css_new = """.theme-btn {
  background: transparent;
  border: none;
  color: var(--text-main);
  font-size: 1.2rem;
  cursor: pointer;
  padding: 0.5rem;
  display: flex;
  align-items: center;
}
.mobile-menu-btn {
  display: none;"""
css = css.replace(mobile_menu_css_old, mobile_menu_css_new)

hero_old = """.hero {
  padding: 6rem 0;
  border-bottom: 1px solid var(--border-color);
  margin-bottom: 4rem;
}

.hero h1 {"""
hero_new = """.hero {
  padding: 6rem 0;
  border-bottom: 1px solid var(--border-color);
  margin-bottom: 4rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 4rem;
}

.hero-content {
  flex: 1;
}

.hero h1 {"""
css = css.replace(hero_old, hero_new)

profile_old = """.profile-img {
  width: 120px;
  height: 120px;
  object-fit: cover;
  margin-bottom: 2rem;
  filter: grayscale(100%);
  border: 1px solid var(--border-color);
}"""
profile_new = """.profile-img {
  width: 350px;
  height: 450px;
  object-fit: cover;
  margin-bottom: 0;
  filter: grayscale(100%);
  border: 1px solid var(--border-color);
}"""
css = css.replace(profile_old, profile_new)

responsive_old = """@media (max-width: 768px) {
  .hero {
    padding: 3rem 0;
  }
  .mobile-menu-btn {"""
responsive_new = """@media (max-width: 768px) {
  .hero {
    padding: 3rem 0;
    flex-direction: column-reverse;
    text-align: center;
    gap: 2rem;
  }
  .profile-img {
    width: 250px;
    height: 300px;
    margin-bottom: 0;
  }
  .mobile-menu-btn {"""
css = css.replace(responsive_old, responsive_new)

with open(css_path, 'w', encoding='utf-8') as f:
    f.write(css)

# --- 3. Update script.js ---
js_path = os.path.join(base_path, 'script.js')
with open(js_path, 'r', encoding='utf-8') as f:
    js = f.read()

if '// Theme Switcher' not in js:
    theme_js = """
    // Theme Switcher
    const themeToggle = document.querySelectorAll('.theme-btn');
    const currentTheme = localStorage.getItem('theme') || 'dark';
    
    themeToggle.forEach(btn => {
        btn.textContent = currentTheme === 'dark' ? '🌞' : '🌙';
        btn.addEventListener('click', () => {
            let theme = document.documentElement.getAttribute('data-theme');
            let newTheme = theme === 'dark' ? 'light' : 'dark';
            
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            
            themeToggle.forEach(b => b.textContent = newTheme === 'dark' ? '🌞' : '🌙');
        });
    });
"""
    js = js.replace("document.addEventListener('DOMContentLoaded', () => {", "document.addEventListener('DOMContentLoaded', () => {" + theme_js)

render_tasks_old = """        const renderTasks = () => {
            taskList.innerHTML = '';
            tasks.forEach((task, index) => {"""
render_tasks_new = """        const renderTasks = () => {
            taskList.innerHTML = '';
            if (tasks.length === 0) {
                taskList.innerHTML = `<li style="text-align:center; padding:3rem 0; color:var(--text-muted); border-bottom: none;">No tasks found. Add a task to get started!</li>`;
                return;
            }
            tasks.forEach((task, index) => {"""
js = js.replace(render_tasks_old, render_tasks_new)

with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js)
