document.addEventListener('DOMContentLoaded', () => {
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

    // 1. Mobile Menu Toggle
    const menuBtn = document.querySelector('.mobile-menu-btn');
    const mainNav = document.querySelector('.main-nav');

    if (menuBtn && mainNav) {
        menuBtn.addEventListener('click', () => {
            mainNav.classList.toggle('active');
            
            // Animate hamburger icon
            const spans = menuBtn.querySelectorAll('span');
            if (mainNav.classList.contains('active')) {
                spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)';
                spans[1].style.opacity = '0';
                spans[2].style.transform = 'rotate(-45deg) translate(5px, -5px)';
            } else {
                spans[0].style.transform = 'none';
                spans[1].style.opacity = '1';
                spans[2].style.transform = 'none';
            }
        });
    }

    // 2. Academic Planner Logic (DOM Manipulation, Event Handling, Arrays)
    const taskInput = document.getElementById('taskInput');
    const addTaskBtn = document.getElementById('addTaskBtn');
    const taskList = document.getElementById('taskList');

    if (taskInput && addTaskBtn && taskList) {
        let tasks = JSON.parse(localStorage.getItem('tasks')) || [];

        const renderTasks = () => {
            taskList.innerHTML = '';
            if (tasks.length === 0) {
                taskList.innerHTML = `<li style="text-align:center; padding:3rem 0; color:var(--text-muted); border-bottom: none;">No tasks found. Add a task to get started!</li>`;
                return;
            }
            tasks.forEach((task, index) => {
                const li = document.createElement('li');
                li.className = `task-item ${task.completed ? 'completed' : ''}`;
                
                li.innerHTML = `
                    <span class="task-text">${task.text}</span>
                    <div class="task-actions">
                        <button class="btn-complete" onclick="toggleTask(${index})">
                            ${task.completed ? 'Undo' : 'Complete'}
                        </button>
                        <button class="btn-delete" onclick="deleteTask(${index})">Delete</button>
                    </div>
                `;
                taskList.appendChild(li);
            });
        };

        const addTask = () => {
            const text = taskInput.value.trim();
            if (text) {
                tasks.push({ text, completed: false });
                localStorage.setItem('tasks', JSON.stringify(tasks));
                taskInput.value = '';
                renderTasks();
            } else {
                alert('Please enter a task.');
            }
        };

        window.toggleTask = (index) => {
            tasks[index].completed = !tasks[index].completed;
            localStorage.setItem('tasks', JSON.stringify(tasks));
            renderTasks();
        };

        window.deleteTask = (index) => {
            tasks.splice(index, 1);
            localStorage.setItem('tasks', JSON.stringify(tasks));
            renderTasks();
        };

        addTaskBtn.addEventListener('click', addTask);
        taskInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') addTask();
        });

        renderTasks(); // Initial render
    }

    // 3. Contact Form Validation
    const contactForm = document.getElementById('contactForm');
    
    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            const name = document.getElementById('name').value.trim();
            const email = document.getElementById('email').value.trim();
            const phone = document.getElementById('phone').value.trim();
            const message = document.getElementById('message').value.trim();
            
            let isValid = true;
            
            // Validation functions
            const showError = (id, show) => {
                const errorEl = document.getElementById(`${id}Error`);
                if(show) {
                    errorEl.style.display = 'block';
                    isValid = false;
                } else {
                    errorEl.style.display = 'none';
                }
            }

            // No empty fields
            showError('name', name === '');
            showError('message', message === '');
            
            // Email format
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            showError('email', !emailRegex.test(email));
            
            // Phone number (only digits, and not empty)
            const phoneRegex = /^\d+$/;
            showError('phone', !phoneRegex.test(phone) || phone === '');

            if (isValid) {
                alert('Thank you for your message! The form has been validated and submitted successfully.');
                contactForm.reset();
            }
        });
    }
});
