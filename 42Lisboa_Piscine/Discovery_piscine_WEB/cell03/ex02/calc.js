const calculator = document.getElementById("calculator");
const firstInput = document.getElementById("first-value");
const secondInput = document.getElementById("second-value");
const operatorInput = document.getElementById("operator");

calculator.addEventListener("submit", (event) => {
	event.preventDefault();

	const firstText = firstInput.value;
	const secondText = secondInput.value;
	if (!/^\d+$/.test(firstText) || !/^\d+$/.test(secondText)) {
		alert("Error :(");
		return;
	}

	const first = Number(firstText);
	const second = Number(secondText);
	if (!Number.isFinite(first) || !Number.isFinite(second)) {
		alert("Error :(");
		return;
	}

	const operator = operatorInput.value;
	if ((operator === "/" || operator === "%") && second === 0) {
		alert("It's over 9000!");
		return;
	}

	let result;
	switch (operator) {
		case "+":
			result = first + second;
			break;
		case "-":
			result = first - second;
			break;
		case "*":
			result = first * second;
			break;
		case "/":
			result = first / second;
			break;
		case "%":
			result = first % second;
			break;
		default:
			alert("Error :(");
			return;
	}

	alert(result);
	console.log(result);
});

setInterval(() => {
	alert("Please, use me...");
}, 30000);
