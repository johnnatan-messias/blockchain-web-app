# Example of makefile for a Python project.

# Tip to Makefile: Use .PHONY on names that make should interpret like a command
# and not like a file.
.PHONY: test tests run clean

test tests:
	@PYTHONPATH="$(shell pwd)/src" \
	pytest -v --html="test_results/`(date +%Y_%m_%d_%H_%M_%S)`.html"  -- src/ \
	|| >&2 echo "\033[1m\033[91mTESTS FAILED\033[0m Did you installed dependencies with: \033[93m'pip install -r requirements.txt'\033[0m" \
	&& false

clean:
	find src/ -name "*.pyc" -type f -exec rm '{}' \;
	find src/ -name "__pycache__" -type d -exec rm -r '{}' \;

run:
	@cd src/; \
	python run.py --routine api web-app
