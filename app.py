from flask import Flask, request, jsonify
import time

app = Flask(__name__)
vendors = {}

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    phone = data.get("phone")
    if not phone:
        return jsonify({"error": "phone required"}), 400
    vid = phone
    vendors[vid] = {"phone": phone, "balance": 0.0, "payments": []}
    return jsonify({"vendor_id": vid, "qr_url": f"https://zybyn.co/pay/{vid}"})

@app.route('/pay/<vid>', methods=['POST'])
def pay(vid):
    if vid not in vendors:
        return jsonify({"error": "vendor not found"}), 404
    amount = float(request.json.get("amount", 0))
    if amount <= 0:
        return jsonify({"error": "invalid amount"}), 400
    fee = amount * 0.0088
    net = amount - fee
    vendors[vid]["balance"] += net
    vendors[vid]["payments"].append({
        "amount_cop": amount,
        "net_received": net,
        "fee": fee,
        "timestamp": time.time()
    })
    return jsonify({
        "status": "success",
        "net_received": round(net, 2),
        "fee": round(fee, 2)
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
