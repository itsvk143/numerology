from flask import Flask, request, jsonify, render_template
import os
from numerology_data import (
    PYTHAGOREAN_MAP,
    CHALDEAN_MAP,
    VOWELS,
    NUMBER_KEYWORDS,
    DESCRIPTIONS,
    LOSHU_CELLS,
    LOSHU_INTERPRETATIONS,
    LOSHU_PLANES,
    BIRTHDAY_DESCRIPTIONS,
    KARMIC_LESSON_DESCRIPTIONS,
    KARMIC_DEBT_DESCRIPTIONS,
    CHALLENGE_DESCRIPTIONS
)

app = Flask(__name__, template_folder='templates', static_folder='static')

def reduce_number(num, master_numbers={11, 22, 33}):
    if num in master_numbers:
        return num
    while num > 9:
        if num in master_numbers:
            return num
        num = sum(int(digit) for digit in str(num))
    return num

def reduce_and_track_debts(num, allow_master=True):
    steps = [num]
    curr = num
    while curr > 9:
        if allow_master and curr in (11, 22, 33):
            break
        curr = sum(int(d) for d in str(curr))
        steps.append(curr)
    
    debts = [s for s in steps if s in (13, 14, 16, 19)]
    return curr, debts

def calculate_challenges(month, day, year):
    # Challenges are calculated using single-digit reductions
    m_val = reduce_number(month, master_numbers=set())
    d_val = reduce_number(day, master_numbers=set())
    y_val = reduce_number(year, master_numbers=set())
    
    ch1 = abs(m_val - d_val)
    ch2 = abs(d_val - y_val)
    ch3 = abs(ch1 - ch2)
    ch4 = abs(m_val - y_val)
    
    return [ch1, ch2, ch3, ch4]

def calculate_numerology(name, birthdate=None, system="pythagorean"):
    # Clean name: keep letters and spaces
    name_clean = ''.join(c.upper() for c in name if c.isalpha() or c.isspace())
    
    # Choose mapping system
    mapping = PYTHAGOREAN_MAP if system == "pythagorean" else CHALDEAN_MAP
    
    letter_breakdown = []
    destiny_sum = 0
    soul_urge_sum = 0
    personality_sum = 0
    
    # Process each character
    for char in name_clean:
        if char.isspace():
            letter_breakdown.append({
                'char': char,
                'val': 0,
                'is_vowel': False,
                'is_space': True
            })
            continue
            
        val = mapping.get(char, 0)
        is_vowel = char in VOWELS
        
        letter_breakdown.append({
            'char': char,
            'val': val,
            'is_vowel': is_vowel,
            'is_space': False
        })
        
        destiny_sum += val
        if is_vowel:
            soul_urge_sum += val
        else:
            personality_sum += val
            
    destiny_num, destiny_debts = reduce_and_track_debts(destiny_sum)
    soul_urge_num, soul_urge_debts = reduce_and_track_debts(soul_urge_sum)
    personality_num, personality_debts = reduce_and_track_debts(personality_sum)
    
    # Calculate Karmic Lessons (Missing digits in name letter_breakdown)
    present_digits = set(item['val'] for item in letter_breakdown if not item['is_space'] and item['val'] > 0)
    missing_digits = [i for i in range(1, 10) if i not in present_digits]
    karmic_lessons = []
    for digit in missing_digits:
        karmic_lessons.append({
            'number': digit,
            'description': KARMIC_LESSON_DESCRIPTIONS[digit]
        })
    
    result = {
        'system': system,
        'name': name_clean,
        'breakdown': letter_breakdown,
        'karmic_lessons': karmic_lessons,
        'destiny': {
            'sum': destiny_sum,
            'number': destiny_num,
            'keywords': NUMBER_KEYWORDS.get(destiny_num, []),
            'description': DESCRIPTIONS['destiny'].get(destiny_num, "")
        },
        'soul_urge': {
            'sum': soul_urge_sum,
            'number': soul_urge_num,
            'keywords': NUMBER_KEYWORDS.get(soul_urge_num, []),
            'description': DESCRIPTIONS['soul_urge'].get(soul_urge_num, "")
        },
        'personality': {
            'sum': personality_sum,
            'number': personality_num,
            'keywords': NUMBER_KEYWORDS.get(personality_num, []),
            'description': DESCRIPTIONS['personality'].get(personality_num, "")
        }
    }
    
    # Track accumulated debts
    accumulated_debts = set(destiny_debts + soul_urge_debts + personality_debts)
    
    if birthdate:
        try:
            parts = birthdate.split('-')
            if len(parts) == 3:
                year = int(parts[0])
                month = int(parts[1])
                day = int(parts[2])
                
                m_num = reduce_number(month)
                d_num = reduce_number(day)
                y_num = reduce_number(year)
                
                lp_sum = m_num + d_num + y_num
                lp_num, lp_debts = reduce_and_track_debts(lp_sum)
                
                for debt in lp_debts:
                    accumulated_debts.add(debt)
                
                # Birthday number is the reduced day of birth
                birthday_num = reduce_number(day)
                
                result['life_path'] = {
                    'birthdate': birthdate,
                    'month_reduced': m_num,
                    'day_reduced': d_num,
                    'year_reduced': y_num,
                    'sum': lp_sum,
                    'number': lp_num,
                    'keywords': NUMBER_KEYWORDS.get(lp_num, []),
                    'description': DESCRIPTIONS['life_path'].get(lp_num, "")
                }
                
                result['birthday'] = {
                    'number': birthday_num,
                    'description': BIRTHDAY_DESCRIPTIONS.get(birthday_num, "")
                }
                
                # Challenges calculations
                ch_list = calculate_challenges(month, day, year)
                challenge_names = ["1st Challenge", "2nd Challenge", "3rd Challenge (Main)", "4th Challenge"]
                result['challenges'] = []
                for idx, ch in enumerate(ch_list):
                    result['challenges'].append({
                        'name': challenge_names[idx],
                        'number': ch,
                        'description': CHALLENGE_DESCRIPTIONS[ch]
                    })
                
                # Lo Shu Grid Calculations
                def reduce_to_single_digit(num):
                    while num > 9:
                        num = sum(int(d) for d in str(num))
                    return num
                
                driver_num = reduce_to_single_digit(day)
                conductor_num = reduce_to_single_digit(lp_num)
                
                dob_digits = [int(d) for d in f"{parts[0]}{parts[1]}{parts[2]}" if d != '0']
                all_loshu_digits = dob_digits + [driver_num, conductor_num]
                
                loshu_counts = {i: all_loshu_digits.count(i) for i in range(1, 10)}
                
                completed_planes = []
                for p_key, p_val in LOSHU_PLANES.items():
                    if all(loshu_counts[cell] > 0 for cell in p_val['cells']):
                        completed_planes.append({
                            'key': p_key,
                            'name': p_val['name'],
                            'type': p_val['type'],
                            'cells': p_val['cells'],
                            'description': p_val['description']
                        })
                
                result['loshu'] = {
                    'driver': driver_num,
                    'conductor': conductor_num,
                    'completed_planes': completed_planes,
                    'grid': {
                        str(i): {
                            'number': i,
                            'count': count,
                            'digits_str': str(i) * count,
                            'name': LOSHU_CELLS[i]['name'],
                            'element': LOSHU_CELLS[i]['element'],
                            'direction': LOSHU_CELLS[i]['direction'],
                            'significance': LOSHU_CELLS[i]['significance'],
                            'interpretation': LOSHU_INTERPRETATIONS[i].get(count if count <= 4 else 4, "")
                        } for i, count in loshu_counts.items()
                    }
                }
        except Exception:
            pass
            
    # Compile final list of Karmic Debts detected
    karmic_debts = []
    for debt in sorted(accumulated_debts):
        karmic_debts.append({
            'number': debt,
            'description': KARMIC_DEBT_DESCRIPTIONS[debt]
        })
    result['karmic_debts'] = karmic_debts
    
    return result

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/calculate', methods=['POST'])
def calculate():
    data = request.get_json() or {}
    name = data.get('name', '').strip()
    birthdate = data.get('birthdate', '').strip() or None
    system = data.get('system', 'pythagorean').lower()
    
    if not name:
        return jsonify({'error': 'Name is required.'}), 400
        
    if system not in ('pythagorean', 'chaldean'):
        return jsonify({'error': 'Invalid numerology system.'}), 400
        
    result = calculate_numerology(name, birthdate=birthdate, system=system)
    return jsonify(result)

if __name__ == '__main__':
    # Bind to 0.0.0.0 to make it accessible if needed
    app.run(debug=True, host='0.0.0.0', port=5001)
