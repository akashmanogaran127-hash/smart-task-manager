let user_id = localStorage.getItem("user_id");


function login() {
    fetch("/login", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            username: username.value,
            password: password.value
        })
    })
    .then(async res => {

       
        const text = await res.text();

        try {
            const data = JSON.parse(text);
            console.log("LOGIN RESPONSE:", data);

            if (!data.user_id) {
                alert("Login failed");
                return;
            }

            localStorage.setItem("user_id", data.user_id);
            window.location = "/dashboard";

        } catch (e) {
            console.error("NOT JSON RESPONSE:", text);
            alert("Server error: Not JSON returned");
        }
    });
}


function register() {
    fetch("/register", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            username: username.value,
            password: password.value
        })
    }).then(() => window.location = "/login");
}


function loadTasks() {
    user_id = localStorage.getItem("user_id");

    fetch(`/tasks/${user_id}`)
    .then(res => res.json())
    .then(data => {
        let html = "";

        let total = data.length;
        let completed = data.filter(t => t.status === "Completed").length;
        let pending = total - completed;

        document.getElementById("total").innerText = total;
        document.getElementById("completed").innerText = completed;
        document.getElementById("pending").innerText = pending;

        data.forEach(t => {
            html += `
            <div class="task">
                <div>
                    <b>${t.title}</b>
                    <p>${t.status}</p>
                </div>
                <span>${t.priority}</span>
            </div>`;
        });

        document.getElementById("tasks").innerHTML = html;
    });
}

function addTask() {
    fetch("/tasks", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            title: title.value,
            description: desc.value,
            priority: priority.value,
            user_id: parseInt(localStorage.getItem("user_id"))
        })
    }).then(() => loadTasks());
}

function logout() {
    localStorage.clear();
    window.location = "/login";
}

if (window.location.pathname === "/dashboard") {
    loadTasks();
}