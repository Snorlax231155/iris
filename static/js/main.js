document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements - Sliders & Values
    const sepalLen = document.getElementById('sepal_length');
    const sepalLenVal = document.getElementById('sepal-len-val');
    const sepalWid = document.getElementById('sepal_width');
    const sepalWidVal = document.getElementById('sepal-wid-val');
    
    const petalLen = document.getElementById('petal_length');
    const petalLenVal = document.getElementById('petal-len-val');
    const petalWid = document.getElementById('petal_width');
    const petalWidVal = document.getElementById('petal-wid-val');

    // DOM Elements - Layouts
    const form = document.getElementById('iris-form');
    const resultPlaceholder = document.getElementById('result-placeholder');
    const resultDisplay = document.getElementById('result-display');
    const loadingOverlay = document.getElementById('loading-overlay');

    // DOM Elements - Results
    const predictedSpeciesEl = document.getElementById('predicted-species');
    const probSetosaEl = document.getElementById('prob-setosa');
    const barSetosaEl = document.getElementById('bar-setosa');
    const probVersicolorEl = document.getElementById('prob-versicolor');
    const barVersicolorEl = document.getElementById('bar-versicolor');
    const probVirginicaEl = document.getElementById('prob-virginica');
    const barVirginicaEl = document.getElementById('bar-virginica');

    // Event listeners to update slider value labels in real-time
    sepalLen.addEventListener('input', (e) => {
        sepalLenVal.textContent = parseFloat(e.target.value).toFixed(1) + ' cm';
    });
    sepalWid.addEventListener('input', (e) => {
        sepalWidVal.textContent = parseFloat(e.target.value).toFixed(1) + ' cm';
    });
    petalLen.addEventListener('input', (e) => {
        petalLenVal.textContent = parseFloat(e.target.value).toFixed(1) + ' cm';
    });
    petalWid.addEventListener('input', (e) => {
        petalWidVal.textContent = parseFloat(e.target.value).toFixed(1) + ' cm';
    });

    // Form Submission
    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Prepare request body
        const payload = {
            sepal_length: parseFloat(sepalLen.value),
            sepal_width: parseFloat(sepalWid.value),
            petal_length: parseFloat(petalLen.value),
            petal_width: parseFloat(petalWid.value)
        };

        // Show loading screen
        loadingOverlay.classList.remove('hidden');

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });

            if (!response.ok) {
                throw new Error('Iris Predictor API failed or returned an error.');
            }

            const data = await response.json();
            const predictedSpecies = data.species;
            const probs = data.probabilities; // Map of { Setosa: float, Versicolor: float, Virginica: float }

            // Add delay for high-fidelity user experience
            setTimeout(() => {
                loadingOverlay.classList.add('hidden');
                resultPlaceholder.classList.add('hidden');
                resultDisplay.classList.remove('hidden');

                // Update text
                predictedSpeciesEl.textContent = `Iris ${predictedSpecies}`;

                // Calculate percent values
                const setosaPct = Math.round(probs.setosa * 100);
                const versicolorPct = Math.round(probs.versicolor * 100);
                const virginicaPct = Math.round(probs.virginica * 100);

                // Update text percentages
                probSetosaEl.textContent = setosaPct + '%';
                probVersicolorEl.textContent = versicolorPct + '%';
                probVirginicaEl.textContent = virginicaPct + '%';

                // Update bar widths to trigger transition animations
                barSetosaEl.style.width = setosaPct + '%';
                barVersicolorEl.style.width = versicolorPct + '%';
                barVirginicaEl.style.width = virginicaPct + '%';

            }, 750);

        } catch (error) {
            console.error('Classification error:', error);
            loadingOverlay.classList.add('hidden');
            alert('An error occurred during classification. Please check backend connection.');
        }
    });
});
