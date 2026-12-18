$(function () {
	const $calculator = $("#calculator");
	const $firstInput = $("#first-value");
	const $secondInput = $("#second-value");
	const $operator = $("#operator");

	$calculator.on("submit", function (event) {
		event.preventDefault();

		const firstText = $firstInput.val().trim();
		const secondText = $secondInput.val().trim();
		if (!/^\d+$/.test(firstText) || !/^\d+$/.test(secondText)) {
			alert("Error :(");
			return;
		}

		const first = Number(firstText);
		const second = Number(secondText);
		const operator = $operator.val();

		if (!Number.isFinite(first) || !Number.isFinite(second)) {
			alert("Error :(");
			return;
		}

		if ((operator === "/" || operator === "%") && second === 0) {
			alert("It's over 9000!");
			return;
		}

		let result;
		switch (operator) {
			case "+": result = first + second; break;
			case "-": result = first - second; break;
			case "*": result = first * second; break;
			case "/": result = first / second; break;
			case "%": result = first % second; break;
			default:
				alert("Error :(");
				return;
		}

		alert(result);
		console.log(result);
	});

	setInterval(function () {
		alert("Please, use me...");
	}, 30000);
});
