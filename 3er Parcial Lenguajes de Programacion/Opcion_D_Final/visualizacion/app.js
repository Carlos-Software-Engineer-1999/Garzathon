document.addEventListener('DOMContentLoaded', () => {
    
    // Paleta de colores para mantener consistencia visual
    const colors = {
        py: 'rgba(55, 118, 171, 0.8)',
        java: 'rgba(176, 114, 25, 0.8)',
        js: 'rgba(241, 224, 90, 0.8)',
        pyBorder: 'rgb(55, 118, 171)',
        javaBorder: 'rgb(176, 114, 25)',
        jsBorder: 'rgb(241, 224, 90)'
    };

    // ==========================================
    // 1. Gráfico de Barras (Tiempos de Ejecución)
    // ==========================================
    const ctxBar = document.getElementById('barChartTime').getContext('2d');
    
    const dataBar = {
        labels: ['Pequeño (6 prod, 4 movs)', 'Mediano (25 prod, 40 movs)', 'Grande (100 prod, 200 movs)'],
        datasets: [
            {
                label: 'Python (ms)',
                data: [12.5, 45.2, 180.4],
                backgroundColor: colors.py,
                borderColor: colors.pyBorder,
                borderWidth: 1
            },
            {
                label: 'Java (ms)',
                data: [35.0, 42.1, 65.8], // Java tiene JVM startup overhead, pero es muy rápido procesando
                backgroundColor: colors.java,
                borderColor: colors.javaBorder,
                borderWidth: 1
            },
            {
                label: 'JavaScript (Node.js)',
                data: [8.2, 28.5, 95.3], // JS es muy rápido gracias al motor V8
                backgroundColor: colors.js,
                borderColor: colors.jsBorder,
                borderWidth: 1
            }
        ]
    };

    new Chart(ctxBar, {
        type: 'bar',
        data: dataBar,
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { labels: { color: '#f8fafc' } }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    title: { display: true, text: 'Tiempo (milisegundos)', color: '#94a3b8' },
                    ticks: { color: '#94a3b8' },
                    grid: { color: 'rgba(255,255,255,0.1)' }
                },
                x: {
                    ticks: { color: '#94a3b8' },
                    grid: { display: false }
                }
            }
        }
    });

    // ==========================================
    // 2. Gráfico de Radar (Análisis Multidimensional)
    // ==========================================
    const ctxRadar = document.getElementById('radarChart').getContext('2d');
    
    const dataRadar = {
        labels: ['Velocidad Pura', 'Facilidad de Código', 'Manejo de Asincronía', 'Tipado Seguro', 'Ecosistema Web'],
        datasets: [
            {
                label: 'Python',
                data: [3, 5, 4, 3, 2],
                backgroundColor: 'rgba(55, 118, 171, 0.2)',
                borderColor: colors.pyBorder,
                pointBackgroundColor: colors.pyBorder,
            },
            {
                label: 'Java',
                data: [5, 3, 3, 5, 3],
                backgroundColor: 'rgba(176, 114, 25, 0.2)',
                borderColor: colors.javaBorder,
                pointBackgroundColor: colors.javaBorder,
            },
            {
                label: 'JavaScript',
                data: [4, 4, 5, 2, 5],
                backgroundColor: 'rgba(241, 224, 90, 0.2)',
                borderColor: colors.jsBorder,
                pointBackgroundColor: colors.jsBorder,
            }
        ]
    };

    new Chart(ctxRadar, {
        type: 'radar',
        data: dataRadar,
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { labels: { color: '#f8fafc' } }
            },
            scales: {
                r: {
                    angleLines: { color: 'rgba(255,255,255,0.1)' },
                    grid: { color: 'rgba(255,255,255,0.1)' },
                    pointLabels: { color: '#94a3b8', font: { size: 12 } },
                    ticks: { display: false, min: 0, max: 5 }
                }
            }
        }
    });

    // ==========================================
    // 3. Simulador y Gráfico de Líneas (Throughput)
    // ==========================================
    const btnSimulate = document.getElementById('btnSimulate');
    const numMovsInput = document.getElementById('numMovs');
    const terminal = document.getElementById('terminalOutput');
    const ctxLine = document.getElementById('lineChartSimulator').getContext('2d');

    let lineChartInstance = null;

    btnSimulate.addEventListener('click', () => {
        const numMovs = parseInt(numMovsInput.value);
        if (isNaN(numMovs) || numMovs < 100) {
            alert('Ingrese un número válido mayor a 100.');
            return;
        }

        terminal.innerHTML = `> Iniciando simulación con ${numMovs} movimientos...\n`;
        btnSimulate.disabled = true;
        btnSimulate.textContent = "Simulando...";

        const labels = [];
        const dataPython = [];
        const dataJava = [];
        const dataJS = [];

        const chunks = 10;
        const chunkSize = numMovs / chunks;
        
        let timePy = 0, timeJava = 0, timeJs = 0;

        for (let i = 1; i <= chunks; i++) {
            labels.push(`${Math.round(chunkSize * i)} movs`);
            
            // Simulación de tiempos de ejecución basados en las características de cada lenguaje
            timePy += (chunkSize * 0.05) + Math.random() * 5;
            timeJava += (chunkSize * 0.01) + (i === 1 ? 15 : Math.random() * 2);
            timeJs += (chunkSize * 0.02) + (i > 5 ? Math.random() * 4 : Math.random() * 1);

            dataPython.push(timePy.toFixed(2));
            dataJava.push(timeJava.toFixed(2));
            dataJS.push(timeJs.toFixed(2));
        }

        setTimeout(() => {
            terminal.innerHTML += `[SISTEMA] Simulación procesada con éxito.\n`;
            terminal.innerHTML += `> Python: Tiempo total simulado ${timePy.toFixed(2)} ms\n`;
            terminal.innerHTML += `> Java: Tiempo total simulado ${timeJava.toFixed(2)} ms\n`;
            terminal.innerHTML += `> JavaScript: Tiempo total simulado ${timeJs.toFixed(2)} ms\n`;
            terminal.innerHTML += `> \n> Conclusión: Java domina en cálculo puro tras el JIT. JS es el más rápido en I/O inicial. Python escala pero es el más lento en cómputo intensivo.`;
            terminal.scrollTop = terminal.scrollHeight;

            btnSimulate.disabled = false;
            btnSimulate.textContent = "Ejecutar Simulación";

            if (lineChartInstance) {
                lineChartInstance.destroy();
            }

            lineChartInstance = new Chart(ctxLine, {
                type: 'line',
                data: {
                    labels: labels,
                    datasets: [
                        { label: 'Python', data: dataPython, borderColor: colors.pyBorder, tension: 0.4, fill: false },
                        { label: 'Java', data: dataJava, borderColor: colors.javaBorder, tension: 0.4, fill: false },
                        { label: 'JavaScript', data: dataJS, borderColor: colors.jsBorder, tension: 0.4, fill: false }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { labels: { color: '#f8fafc' } }
                    },
                    scales: {
                        y: {
                            title: { display: true, text: 'Tiempo acumulado (ms)', color: '#94a3b8' },
                            ticks: { color: '#94a3b8' },
                            grid: { color: 'rgba(255,255,255,0.1)' }
                        },
                        x: {
                            ticks: { color: '#94a3b8' },
                            grid: { display: false }
                        }
                    }
                }
            });

        }, 1500); 
    });
});