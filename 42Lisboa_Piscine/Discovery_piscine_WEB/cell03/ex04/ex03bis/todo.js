$(function () {
	const $todoList = $("#ft_list");
	const cookieName = "ft_todos_jquery";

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
		$todoList.empty();
		todos.forEach((todo) => {
			$("<div>")
				.addClass("todo-item")
				.attr({ role: "button", tabindex: 0 })
				.text(todo)
				.appendTo($todoList);
		});
	}

	function removeTodo($item) {
		if (!window.confirm("Do you want to remove this TO DO?")) {
			return;
		}

		const index = $item.index();
		if (index === -1) {
			return;
		}

		todos.splice(index, 1);
		$item.remove();
		saveTodos();
	}

	$("#new-todo").on("click", function () {
		const todo = window.prompt("Enter a new TO DO:");
		if (todo === null || todo.trim() === "") {
			return;
		}

		todos.unshift(todo.trim());
		renderTodos();
		saveTodos();
	});

	$todoList.on("click", ".todo-item", function () {
		removeTodo($(this));
	});

	$todoList.on("keydown", ".todo-item", function (event) {
		if (event.key === "Enter" || event.key === " ") {
			event.preventDefault();
			removeTodo($(this));
		}
	});

	renderTodos();
});
