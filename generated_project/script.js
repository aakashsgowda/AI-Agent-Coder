// Initialize display value and operator variables
let currentInput = '0';
let previousInput = null;
let operator = null;

// Function to update the display area
function updateDisplay(value) {
    const display = document.getElementById('display');
    display.textContent = value;
}

// Function to clear the calculator
function clearCalculator() {
    currentInput = '0';
    previousInput = null;
    operator = null;
    updateDisplay(currentInput);
}

// Basic arithmetic operations
function add(a, b) {
    return a + b;
}

function subtract(a, b) {
    return a - b;
}

function multiply(a, b) {
    return a * b;
}

function divide(a, b) {
    if (b === 0) {
        return 'Error'; // Handle division by zero
    }
    return a / b;
}

// Event listeners for buttons
const numberButtons = document.querySelectorAll('.number');
const operatorButtons = document.querySelectorAll('.operator');
const equalsButton = document.querySelector('.equals');
const clearButton = document.querySelector('.clear');
const deleteButton = document.querySelector('.delete');

// Add event listeners for number buttons
numberButtons.forEach(button => {
    button.addEventListener('click', () => {
        const value = button.textContent;
        if (currentInput === '0') {
            currentInput = value; // Replace 0 with the new value
        } else {
            currentInput += value; // Append value
        }
        updateDisplay(currentInput);
    });
});

// Add event listeners for operator buttons
operatorButtons.forEach(button => {
    button.addEventListener('click', () => {
        if (previousInput === null) {
            previousInput = Number(currentInput);
            operator = button.textContent;
            currentInput = '0'; // Reset currentInput after taking input
        } else {
            const current = Number(currentInput);
            previousInput = operate(previousInput, current, operator);
            operator = button.textContent;
            currentInput = '0';
            updateDisplay(previousInput);
        }
    });
});

// Add event listener for equals button
equalsButton.addEventListener('click', () => {
    if (operator && previousInput !== null) {
        const current = Number(currentInput);
        const result = operate(previousInput, current, operator);
        updateDisplay(result);
        currentInput = String(result);
        previousInput = null;
        operator = null;
    }
});

// Add event listener for clear button
clearButton.addEventListener('click', () => {
    clearCalculator();
});

// Basic operation function
function operate(a, b, op) {
    switch (op) {
        case '+': return add(a, b);
        case '-': return subtract(a, b);
        case '*': return multiply(a, b);
        case '/': return divide(a, b);
        default: return b;
    }
}

// Add event listener for delete button (if needed)
deleteButton.addEventListener('click', () => {
    currentInput = currentInput.slice(0, -1) || '0'; // Remove last character
    updateDisplay(currentInput);
});

// Initialize display on load
window.onload = () => updateDisplay(currentInput);
