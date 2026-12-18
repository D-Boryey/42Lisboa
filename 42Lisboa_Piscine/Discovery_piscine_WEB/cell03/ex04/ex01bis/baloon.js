$(function () {
	const $baloon = $("#baloon");
	const colors = ["red", "green", "blue"];
	const originalSize = 200;
	let size = originalSize;
	let colorIndex = 0;

	function updateBaloon() {
		$baloon.css({
			width: `${size}px`,
			height: `${size}px`,
			backgroundColor: colors[colorIndex]
		});
	}

	$baloon.on("click", function () {
		size += 10;
		if (size > 420) {
			size = originalSize;
		}
		colorIndex = (colorIndex + 1) % colors.length;
		updateBaloon();
	});

	$baloon.on("mouseleave", function () {
		size = Math.max(originalSize, size - 5);
		colorIndex = (colorIndex - 1 + colors.length) % colors.length;
		updateBaloon();
	});

	updateBaloon();
});
