document.addEventListener('DOMContentLoaded', () => {
    // State variables
    let currentSystem = 'pythagorean';
    let calculationResults = null;

    // Elements
    const form = document.getElementById('numerology-form');
    const nameInput = document.getElementById('name-input');
    const dateInput = document.getElementById('date-input');
    const nameError = document.getElementById('name-error');
    const systemBtns = document.querySelectorAll('.system-btn');
    const submitBtn = document.getElementById('submit-btn');
    const resultsSection = document.getElementById('results-section');
    
    // Result elements
    const destinyNumEl = document.getElementById('destiny-num');
    const soulUrgeNumEl = document.getElementById('soul-urge-num');
    const personalityNumEl = document.getElementById('personality-num');
    const lifepathNumEl = document.getElementById('lifepath-num');
    const lifepathCard = document.getElementById('lifepath-card');
    
    // Keywords elements
    const destinyKeywordsEl = document.getElementById('destiny-keywords');
    const soulUrgeKeywordsEl = document.getElementById('soul-urge-keywords');
    const personalityKeywordsEl = document.getElementById('personality-keywords');
    const lifepathKeywordsEl = document.getElementById('lifepath-keywords');

    // Grid Container
    const letterGridContainer = document.getElementById('letter-grid-container');

    // Tabs
    const tabBtns = document.querySelectorAll('.tab-btn');
    const lifepathTab = document.getElementById('lifepath-tab');
    const tabTitleEl = document.getElementById('tab-title');
    const tabTextEl = document.getElementById('tab-text');
    const resultCards = document.querySelectorAll('.result-card');

    // Lo Shu Elements
    const loshuSection = document.getElementById('loshu-section');
    const loshuDriver = document.getElementById('loshu-driver');
    const loshuConductor = document.getElementById('loshu-conductor');
    const loshuCells = document.querySelectorAll('.loshu-cell');
    const loshuTitle = document.getElementById('loshu-title');
    const loshuDetailsContent = document.getElementById('loshu-details-content');
    const completedPlanesList = document.getElementById('completed-planes-list');
    
    // Advanced Elements
    const birthdayTab = document.getElementById('birthday-tab');
    const karmicSection = document.getElementById('karmic-section');
    const karmicLessonsList = document.getElementById('karmic-lessons-list');
    const karmicDebtsList = document.getElementById('karmic-debts-list');
    const challengesContainer = document.getElementById('challenges-container');
    const challengesGrid = document.getElementById('challenges-grid');

    // System Selection Handler
    systemBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            systemBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            currentSystem = btn.getAttribute('data-system');
        });
    });

    // Form Submission
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const nameVal = nameInput.value.trim();
        const birthdateVal = dateInput.value;

        // Validation
        if (!nameVal) {
            showError('Name is required.');
            return;
        }

        // Check characters
        const nameRegex = /^[A-Za-z\s]+$/;
        if (!nameRegex.test(nameVal)) {
            showError('Please enter a valid name (letters and spaces only).');
            return;
        }

        hideError();
        setLoadingState(true);

        try {
            const response = await fetch('/api/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    name: nameVal,
                    birthdate: birthdateVal,
                    system: currentSystem
                })
            });

            if (!response.ok) {
                const errData = await response.json();
                throw new Error(errData.error || 'Server error occurred.');
            }

            const data = await response.json();
            calculationResults = data;
            
            displayResults(data);
        } catch (error) {
            alert(error.message || 'Something went wrong. Please try again.');
        } finally {
            setLoadingState(false);
        }
    });

    // Handle Input validation on type
    nameInput.addEventListener('input', () => {
        const val = nameInput.value;
        const nameRegex = /^[A-Za-z\s]*$/; // allow empty while typing
        if (!nameRegex.test(val)) {
            showError('Letters and spaces only, please.');
        } else {
            hideError();
        }
    });

    // Error Handlers
    function showError(msg) {
        nameError.textContent = msg;
        nameError.style.display = 'block';
        nameInput.classList.add('input-error');
    }

    function hideError() {
        nameError.style.display = 'none';
        nameError.textContent = '';
        nameInput.classList.remove('input-error');
    }

    // Loading indicator
    function setLoadingState(isLoading) {
        if (isLoading) {
            submitBtn.disabled = true;
            submitBtn.innerHTML = `
                <div class="spinner-inline"></div>
                <span>Aligning Cosmic Vibrations...</span>
            `;
            // Add a style rule if not already present
            if (!document.getElementById('spinner-style')) {
                const style = document.createElement('style');
                style.id = 'spinner-style';
                style.innerHTML = `
                    .spinner-inline {
                        width: 18px;
                        height: 18px;
                        border: 2px solid rgba(7, 6, 20, 0.2);
                        border-top: 2px solid #070614;
                        border-radius: 50%;
                        animation: spin 0.6s linear infinite;
                    }
                `;
                document.head.appendChild(style);
            }
        } else {
            submitBtn.disabled = false;
            submitBtn.innerHTML = `
                <span>Reveal Cosmic Numbers</span>
                <i class="fa-solid fa-chevron-right btn-arrow"></i>
            `;
        }
    }

    // Render results
    function displayResults(data) {
        // Toggle Life Path Card/Tab visibility
        const hasLifePath = !!data.life_path;
        if (hasLifePath) {
            lifepathCard.classList.remove('hidden');
            lifepathTab.classList.remove('hidden');
            document.querySelector('.results-grid').classList.add('has-lifepath');
        } else {
            lifepathCard.classList.add('hidden');
            lifepathTab.classList.add('hidden');
            document.querySelector('.results-grid').classList.remove('has-lifepath');
        }

        // Show section with fade in
        resultsSection.classList.remove('hidden');
        // Small delay to trigger transition
        setTimeout(() => {
            resultsSection.classList.add('visible');
            resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }, 50);

        // Count up numbers
        animateNumber(destinyNumEl, data.destiny.number);
        animateNumber(soulUrgeNumEl, data.soul_urge.number);
        animateNumber(personalityNumEl, data.personality.number);
        if (hasLifePath) {
            animateNumber(lifepathNumEl, data.life_path.number);
        }

        // Keywords
        renderKeywords(destinyKeywordsEl, data.destiny.keywords);
        renderKeywords(soulUrgeKeywordsEl, data.soul_urge.keywords);
        renderKeywords(personalityKeywordsEl, data.personality.keywords);
        if (hasLifePath) {
            renderKeywords(lifepathKeywordsEl, data.life_path.keywords);
        }

        // Letter Breakdown Grid
        renderLetterGrid(data.breakdown);

        // Lo Shu Grid display
        if (data.loshu) {
            loshuSection.classList.remove('hidden');
            loshuDriver.textContent = data.loshu.driver;
            loshuConductor.textContent = data.loshu.conductor;
            
            // Render Completed Planes list and track plane cells
            completedPlanesList.innerHTML = '';
            const completedCellIds = new Set();
            
            if (data.loshu.completed_planes && data.loshu.completed_planes.length > 0) {
                data.loshu.completed_planes.forEach(plane => {
                    plane.cells.forEach(c => completedCellIds.add(c.toString()));
                    
                    const li = document.createElement('li');
                    li.className = 'completed-plane-item';
                    li.innerHTML = `
                        <div class="completed-plane-name">
                            <span>${plane.name}</span>
                            <span class="completed-plane-type">${plane.type}</span>
                        </div>
                        <div class="completed-plane-desc">${plane.description}</div>
                    `;
                    completedPlanesList.appendChild(li);
                });
            } else {
                const li = document.createElement('li');
                li.className = 'completed-plane-empty';
                li.textContent = 'No fully completed planes in your grid.';
                completedPlanesList.appendChild(li);
            }
            
            loshuCells.forEach(cell => {
                const cellNum = cell.getAttribute('data-cell');
                const cellData = data.loshu.grid[cellNum];
                const contentEl = cell.querySelector('.cell-content');
                
                contentEl.textContent = cellData.digits_str || '-';
                
                if (cellData.count > 0) {
                    cell.classList.add('populated');
                } else {
                    cell.classList.remove('populated');
                }
                
                // Highlight cells in completed planes
                if (completedCellIds.has(cellNum)) {
                    cell.classList.add('completed-plane');
                } else {
                    cell.classList.remove('completed-plane');
                }
                
                cell.classList.remove('selected');
            });
            
            // Reset description panel
            loshuTitle.textContent = "Lo Shu Grid Analysis";
            loshuDetailsContent.innerHTML = `
                <p class="tab-content-text">Click on any cell in the Lo Shu Grid to view its element, direction, core significance, and frequency analysis based on your birth date.</p>
            `;
        } else {
            loshuSection.classList.add('hidden');
        }

        // Toggle Birthday Tab visibility
        if (data.birthday) {
            birthdayTab.classList.remove('hidden');
        } else {
            birthdayTab.classList.add('hidden');
        }

        // Render Karmic Lessons
        karmicLessonsList.innerHTML = '';
        if (data.karmic_lessons && data.karmic_lessons.length > 0) {
            data.karmic_lessons.forEach(lesson => {
                const li = document.createElement('li');
                li.className = 'karmic-lesson-item';
                li.innerHTML = `
                    <div class="karmic-lesson-num-badge">${lesson.number}</div>
                    <div class="karmic-lesson-desc">${lesson.description}</div>
                `;
                karmicLessonsList.appendChild(li);
            });
        } else {
            const li = document.createElement('li');
            li.className = 'karmic-lesson-empty';
            li.innerHTML = `<i class="fa-solid fa-circle-check"></i> No Karmic Lessons! Your name contains all number vibrations (1-9).`;
            karmicLessonsList.appendChild(li);
        }

        // Render Karmic Debts
        karmicDebtsList.innerHTML = '';
        if (data.karmic_debts && data.karmic_debts.length > 0) {
            data.karmic_debts.forEach(debt => {
                const div = document.createElement('div');
                div.className = 'karmic-debt-item';
                div.innerHTML = `
                    <div class="karmic-debt-title">Karmic Debt ${debt.number}/${reduceNumberWithoutMaster(debt.number)}</div>
                    <div class="karmic-debt-desc">${debt.description}</div>
                `;
                karmicDebtsList.appendChild(div);
            });
        } else {
            const div = document.createElement('div');
            div.className = 'karmic-debt-empty';
            div.innerHTML = `<i class="fa-solid fa-circle-check"></i> No Karmic Debts detected in your core numbers.`;
            karmicDebtsList.appendChild(div);
        }

        // Render Challenges (if birthdate/life_path is provided)
        if (data.challenges && data.challenges.length > 0) {
            challengesContainer.classList.remove('hidden');
            challengesGrid.innerHTML = '';
            data.challenges.forEach(ch => {
                const div = document.createElement('div');
                div.className = 'challenge-item';
                div.innerHTML = `
                    <span class="challenge-stage-name">${ch.name}</span>
                    <div class="challenge-number">${ch.number}</div>
                    <p class="challenge-desc">${ch.description}</p>
                `;
                challengesGrid.appendChild(div);
            });
        } else {
            challengesContainer.classList.add('hidden');
        }

        // Show Karmic & Challenges Section
        karmicSection.classList.remove('hidden');

        // Helper to reduce numbers for display (e.g. 16 -> 7)
        function reduceNumberWithoutMaster(n) {
            while (n > 9) {
                n = Array.from(String(n), Number).reduce((a, b) => a + b, 0);
            }
            return n;
        }

        // Active first tab
        switchTab('destiny');
    }

    // Dynamic Keyword badges
    function renderKeywords(container, keywords) {
        container.innerHTML = '';
        keywords.forEach(keyword => {
            const badge = document.createElement('span');
            badge.className = 'keyword-badge';
            badge.textContent = keyword;
            container.appendChild(badge);
        });
    }

    // Letter grid builder
    function renderLetterGrid(breakdown) {
        letterGridContainer.innerHTML = '';
        breakdown.forEach((item, index) => {
            const box = document.createElement('div');
            
            if (item.is_space) {
                box.className = 'letter-box space';
                box.innerHTML = '&nbsp;';
            } else {
                box.className = `letter-box ${item.is_vowel ? 'vowel' : 'consonant'}`;
                
                const charEl = document.createElement('span');
                charEl.className = 'letter-char';
                charEl.textContent = item.char;
                
                const valEl = document.createElement('span');
                valEl.className = 'letter-val';
                valEl.textContent = item.val;
                
                box.appendChild(charEl);
                box.appendChild(valEl);
            }
            
            // Sequential animation entry delay
            box.style.opacity = '0';
            box.style.transform = 'scale(0.8) translateY(10px)';
            box.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
            
            letterGridContainer.appendChild(box);
            
            setTimeout(() => {
                box.style.opacity = '1';
                box.style.transform = 'scale(1) translateY(0)';
            }, index * 40);
        });
    }

    // Number count-up animation
    function animateNumber(element, targetVal) {
        let current = 0;
        const duration = 800; // ms
        const stepTime = Math.max(Math.floor(duration / targetVal), 30);
        
        element.textContent = '0';
        element.style.transform = 'scale(0.8)';
        
        const timer = setInterval(() => {
            current += 1;
            if (current >= targetVal) {
                element.textContent = targetVal;
                element.style.transform = 'scale(1)';
                clearInterval(timer);
            } else {
                element.textContent = current;
            }
        }, stepTime);
    }

    // Tab Switcher
    function switchTab(tabName) {
        tabBtns.forEach(btn => {
            if (btn.getAttribute('data-tab') === tabName) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });

        // Set card active visual
        resultCards.forEach(card => {
            if (card.getAttribute('data-target') === tabName) {
                card.classList.add('active');
            } else {
                card.classList.remove('active');
            }
        });

        if (!calculationResults) return;

        let title = '';
        let number = 0;
        let dataObj = null;

        if (tabName === 'destiny') {
            title = 'Destiny (Expression) Number';
            dataObj = calculationResults.destiny;
        } else if (tabName === 'soul_urge') {
            title = "Soul Urge (Heart's Desire) Number";
            dataObj = calculationResults.soul_urge;
        } else if (tabName === 'personality') {
            title = 'Personality Number';
            dataObj = calculationResults.personality;
        } else if (tabName === 'life_path' && calculationResults.life_path) {
            title = 'Life Path Number';
            dataObj = calculationResults.life_path;
        } else if (tabName === 'birthday' && calculationResults.birthday) {
            title = 'Birthday Number';
            dataObj = calculationResults.birthday;
        }

        if (dataObj) {
            tabTitleEl.innerHTML = `${title}: <span style="color: var(--gold); font-family: var(--font-playfair); font-size: 1.6rem; font-weight: 700;">${dataObj.number}</span>`;
            tabTextEl.innerHTML = dataObj.description;
        }
    }

    // Tab Button Event Listeners
    tabBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const tab = btn.getAttribute('data-tab');
            switchTab(tab);
        });
    });

    // Clicking top cards switches active tabs below
    resultCards.forEach(card => {
        card.addEventListener('click', () => {
            const target = card.getAttribute('data-target');
            if (target) {
                switchTab(target);
                
                // Scroll description viewport into view if on mobile/small screen
                const viewport = document.getElementById('description-viewport');
                const isMobile = window.innerWidth <= 900;
                if (isMobile) {
                    viewport.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
                }
            }
        });
    });

    // Lo Shu Grid Cell Clicks
    loshuCells.forEach(cell => {
        cell.addEventListener('click', () => {
            if (!calculationResults || !calculationResults.loshu) return;
            
            loshuCells.forEach(c => c.classList.remove('selected'));
            cell.classList.add('selected');
            
            const cellNum = cell.getAttribute('data-cell');
            const cellData = calculationResults.loshu.grid[cellNum];
            
            loshuTitle.textContent = cellData.name;
            loshuDetailsContent.innerHTML = `
                <div class="loshu-details-badge-row">
                    <span class="loshu-badge element">Element: ${cellData.element}</span>
                    <span class="loshu-badge direction">Direction: ${cellData.direction}</span>
                    <span class="loshu-badge count">Occurrences: ${cellData.count}</span>
                </div>
                <p class="tab-content-text" style="margin-bottom: 1rem;">
                    <strong>Significance:</strong> ${cellData.significance}
                </p>
                <div class="loshu-sig-section">
                    <div class="loshu-section-title">Frequency Analysis</div>
                    <p class="tab-content-text">
                        ${cellData.interpretation}
                    </p>
                </div>
            `;
            
            // Scroll to details on mobile
            const isMobile = window.innerWidth <= 900;
            if (isMobile) {
                document.getElementById('loshu-details-viewport').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
            }
        });
    });
});
