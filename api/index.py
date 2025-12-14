# -*- coding: utf-8 -*-
"""
Created on Sun Dec 14 15:16:00 2025

@author: Britta
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

# --- SEADISTUS ---
STUDENT_EMAIL = "brimet@taltech.ee"
ALGORITHM_NAME = "PythonStockKeeper"
VERSION = "v1.0.0"

@app.route('/api/decision', methods=['POST'])
def decision():
    # Kontrollime, kas päring on JSON
    data = request.get_json(force=True, silent=True)
    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    # ---------------------------------------------------------
    # 1. HANDSHAKE (Tervitus)
    # ---------------------------------------------------------
    if data.get('handshake') is True:
        return jsonify({
            "ok": True,
            "student_email": STUDENT_EMAIL,
            "algorithm_name": ALGORITHM_NAME,
            "version": VERSION,
            "supports": {"blackbox": True, "glassbox": False},
            "message": "BeerBot ready"
        })

    # ---------------------------------------------------------
    # 2. WEEKLY SIMULATION STEP (Otsustamine)
    # ---------------------------------------------------------
    
    # Võtame ajaloo (weeks massiiv)
    weeks = data.get('weeks', [])
    if not weeks:
        return jsonify({"error": "No weeks data"}), 400

    # Võtame viimase nädala andmed
    current_week = weeks[-1]
    roles_data = current_week.get('roles', {})
    
    response_orders = {}
    role_names = ['retailer', 'wholesaler', 'distributor', 'factory']

    for role in role_names:
        r_data = roles_data.get(role, {})
        
        # --- SINU ALGORITM SIIN ---
        
        # Võtame vajalikud andmed
        inventory = r_data.get('inventory', 0)
        backlog = r_data.get('backlog', 0)
        incoming_orders = r_data.get('incoming_orders', 0)
        
        # Lihtne strateegia: "Target Inventory" (Püüame hoida laos 15 ühikut)
        target_inventory = 15
        
        # Netovaru (kui on backlog, siis see on negatiivne varu)
        net_inventory = inventory - backlog
        
        # Kui palju on puudu eesmärgist?
        gap = target_inventory - net_inventory
        
        # Tellimus = See, mida meilt telliti + puudujäägi katmine
        order_amount = incoming_orders + gap
        
        # Tellimus ei tohi olla negatiivne
        final_order = max(0, order_amount)
        
        # Lisame vastusesse (peab olema täisarv)
        response_orders[role] = int(final_order)

    return jsonify({"orders": response_orders})

# See käivitab serveri, kui paned Spyderis "Run"
if __name__ == '__main__':
    app.run(port=5000, debug=True)

if __name__ == '__main__':
    # LISAMÄRKUS: Spyderis peab olema use_reloader=False, muidu jookseb kokku
    app.run(port=5000, debug=True, use_reloader=False)