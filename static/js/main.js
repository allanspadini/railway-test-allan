document.addEventListener('DOMContentLoaded', () => {
    
    const inflowInput = document.getElementById('inflow');
    const outflowInput = document.getElementById('outflow');
    const excessCalc = document.getElementById('excess_calc');
    
    // TCC Inputs
    const c1Retirement = document.getElementById('c1_retirement');
    const c2Retirement = document.getElementById('c2_retirement');
    const jointChecking = document.getElementById('joint_checking');
    const jointSavings = document.getElementById('joint_savings');
    const jointBrokerage = document.getElementById('joint_brokerage');
    const trustValue = document.getElementById('trust_value');
    const grandTotalElement = document.getElementById('grand_total');

    /* Format a number to currency string */
    function formatCurrency(value) {
        return new Intl.NumberFormat('en-US', {
            style: 'currency',
            currency: 'USD',
            minimumFractionDigits: 2
        }).format(value);
    }
    
    /* Parse float from input safely */
    function getVal(inputElem) {
        if (!inputElem) return 0.0;
        const val = parseFloat(inputElem.value);
        return isNaN(val) ? 0.0 : val;
    }

    /* SACS Calculation */
    function calculateSACS() {
        if (!inflowInput || !outflowInput || !excessCalc) return;
        const inflow = getVal(inflowInput);
        const outflow = getVal(outflowInput);
        const excess = inflow - outflow;
        excessCalc.value = formatCurrency(excess);
    }

    /* TCC Calculation */
    function calculateTCC() {
        if (!grandTotalElement) return;
        
        const r1 = getVal(c1Retirement);
        const r2 = getVal(c2Retirement);
        
        const nonRetirement = getVal(jointChecking) + getVal(jointSavings) + getVal(jointBrokerage);
        const trust = getVal(trustValue);
        
        const grandTotal = r1 + r2 + nonRetirement + trust;
        
        grandTotalElement.textContent = formatCurrency(grandTotal);
    }

    // Attach Event Listeners
    const sacsInputs = [inflowInput, outflowInput];
    sacsInputs.forEach(input => {
        if(input) input.addEventListener('input', calculateSACS);
    });

    const tccInputs = [c1Retirement, c2Retirement, jointChecking, jointSavings, jointBrokerage, trustValue];
    tccInputs.forEach(input => {
        if(input) input.addEventListener('input', calculateTCC);
    });

    // Initial calculations
    calculateSACS();
    calculateTCC();
});
