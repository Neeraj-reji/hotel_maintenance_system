(function() {
    console.log("[Hotel Maintenance Log] Web asset injector successfully loaded into page.");

    function transformLoginPage() {
        // Strict check: Only execute the layout override if we are truly on the login screen route
        if (window.location.pathname === "/login" || window.location.pathname === "/login/") {
            console.log("[Hotel Maintenance Log] Target matching route (/login) identified. Initiating UI override...");

            // 1. Clear out the default website container layout completely
            document.body.innerHTML = '';

            // 2. Inject clean custom CSS directly into the document head
            const style = document.createElement('style');
            style.innerHTML = `
                * {
                    box-sizing: border-box;
                    margin: 0;
                    padding: 0;
                    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
                }
                body, html {
                    height: 100%;
                    width: 100%;
                    overflow: hidden;
                }
                .login-container {
                    height: 100%;
                    width: 100%;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    background: linear-gradient(rgba(0, 0, 0, 0.55), rgba(0, 0, 0, 0.55)), 
                                url('https://images.unsplash.com/photo-1566073771259-6a8506099945?q=80&w=1920') no-repeat center center;
                    background-size: cover;
                    padding: 20px;
                }
                .login-box {
                    background: rgba(255, 255, 255, 0.98);
                    padding: 40px;
                    width: 100%;
                    max-width: 420px;
                    border-radius: 12px;
                    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
                    text-align: center;
                }
                .login-title {
                    font-size: 24px;
                    font-weight: 700;
                    color: #1a202c;
                    margin-bottom: 4px;
                    text-transform: uppercase;
                    letter-spacing: 0.5px;
                }
                .login-subtitle {
                    font-size: 14px;
                    color: #718096;
                    margin-bottom: 30px;
                }
                .form-group {
                    text-align: left;
                    margin-bottom: 20px;
                }
                .form-label {
                    display: block;
                    font-size: 13px;
                    font-weight: 600;
                    color: #4a5568;
                    margin-bottom: 6px;
                }
                .form-input {
                    width: 100%;
                    padding: 12px 16px;
                    border: 1px solid #cbd5e0;
                    border-radius: 6px;
                    font-size: 15px;
                    color: #2d3748;
                    transition: all 0.2s ease;
                }
                .form-input:focus {
                    outline: none;
                    border-color: #3182ce;
                    box-shadow: 0 0 0 3px rgba(49, 130, 206, 0.15);
                }
                .btn-login {
                    width: 100%;
                    padding: 12px;
                    background: #2b6cb0;
                    color: #ffffff;
                    border: none;
                    border-radius: 6px;
                    font-size: 16px;
                    font-weight: 600;
                    cursor: pointer;
                    margin-top: 10px;
                }
                .btn-login:hover {
                    background: #2c5282;
                }
                .login-error {
                    background: #fed7d7;
                    color: #c53030;
                    padding: 10px;
                    border-radius: 6px;
                    font-size: 13px;
                    margin-bottom: 20px;
                    display: none;
                    text-align: left;
                }
            `;
            document.head.appendChild(style);

            // 3. Inject our custom login DOM structure elements
            const container = document.createElement('div');
            container.className = 'login-container';
            container.innerHTML = `
                <div class="login-box">
                    <div class="login-title">Hotel Maintenance</div>
                    <div class="login-subtitle">Management System</div>
                    <div class="login-error" id="error-box"></div>
                    <form id="custom-login-form">
                        <div class="form-group">
                            <label class="form-label">Email or Username</label>
                            <input class="form-input" type="text" id="usr" required autocomplete="username" placeholder="admin@hotel.com">
                        </div>
                        <div class="form-group">
                            <label class="form-label">Password</label>
                            <input class="form-input" type="password" id="pwd" required autocomplete="current-password" placeholder="••••••••">
                        </div>
                        <button class="btn-login" type="submit" id="btn-submit">Login</button>
                    </form>
                </div>
            `;
            document.body.appendChild(container);

            // 4. Bind submission functionality to Frappe's API endpoint
            document.getElementById('custom-login-form').addEventListener('submit', function(e) {
                e.preventDefault();
                
                const errorBox = document.getElementById('error-box');
                const btnSubmit = document.getElementById('btn-submit');
                
                errorBox.style.display = 'none';
                btnSubmit.innerText = 'Verifying...';
                btnSubmit.disabled = true;

                const usr = document.getElementById('usr').value;
                const pwd = document.getElementById('pwd').value;

                fetch('/api/method/login', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'Accept': 'application/json'
                    },
                    body: JSON.stringify({ usr: usr, pwd: pwd })
                })
                .then(response => response.json())
                .then(data => {
                    if (data.message && data.message === "Logged In") {
                        window.location.href = '/desk';
                    } else {
                        throw new Error();
                    }
                })
                .catch(() => {
                    btnSubmit.innerText = 'Login';
                    btnSubmit.disabled = false;
                    errorBox.innerText = 'Authentication Failed: Invalid credentials.';
                    errorBox.style.display = 'block';
                });
            });
        }
    }

    // Run immediately if DOM is ready, otherwise run on load
    if (document.readyState === "complete" || document.readyState === "interactive") {
        transformLoginPage();
    } else {
        window.addEventListener("DOMContentLoaded", transformLoginPage);
    }
})();