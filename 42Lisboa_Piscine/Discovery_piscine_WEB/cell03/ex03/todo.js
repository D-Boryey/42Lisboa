const todoList = document.getElementById("ft_list");
const newTodoButton = document.getElementById("new-todo");
const cookieName = "ft_todos";

function readTodos() {
	const cookie = document.cookie
		.split(";")
		.map((part) => part.trim())
		.find((part) => part.startsWith(`${cookieName}=`));

	if (!cookie) {
		return [];
	}

	try {
		const savedTodos = JSON.parse(decodeURIComponent(cookie.slice(cookieName.length + 1)));
		return Array.isArray(savedTodos)
			? savedTodos.filter((todo) => typeof todo === "string" && todo.trim() !== "")
			: [];
	} catch {
		return [];
	}
}

let todos = readTodos();

function saveTodos() {
	const value = encodeURIComponent(JSON.stringify(todos));
	document.cookie = `${cookieName}=${value}; max-age=31536000; path=/; SameSite=Lax`;
}

function renderTodos() {
	todoList.replaceChildren();

	todos.forEach((todo, index) => {
		const item = document.createElement("div");
		item.className = "todo-item";
		item.textContent = todo;
		item.setAttribute("role", "button");
		item.tabIndex = 0;

		function removeTodo() {
			if (!window.confirm("Do you want to remove this TO DO?")) {
				return;
			}

			todos.splice(index, 1);
			item.remove();
			saveTodos();
			renderTodos();
		}

		item.addEventListener("click", removeTodo);
		item.addEventListener("keydown", (event) => {
			if (event.key === "Enter" || event.key === " ") {
				event.preventDefault();
				removeTodo();
			}
		});

		todoList.append(item);
	});
}

newTodoButton.addEventListener("click", () => {
	const todo = window.prompt("Enter a new TO DO:");
	if (todo === null || todo.trim() === "") {
		return;
	}

	todos.unshift(todo.trim());
	renderTodos();
	saveTodos();
});

renderTodos();
