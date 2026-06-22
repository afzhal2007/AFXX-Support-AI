from flask import Flask, render_template, request, jsonify
from datetime import datetime
import difflib
app = Flask(__name__)
FAQ_DATA = {
    "order":"You can track your order from the Orders page using your order ID.",
    "refund":"Refunds are usually processed within 5 to 7 business days after approval.",
    "return":"You can return eligible products within 7 days of delivery.",
    "delivery":"Standard delivery usually takes 3 to 5 working days.",
    "payment":"We support UPI, cards, net banking, and cash on delivery for selected orders.",
    "cancel":"Orders can be cancelled before they are shipped.",
    "warranty":"Warranty depends on the product category and brand policy.",
    "support":"You can contact human support by clicking the Escalate button."
}
SUGGESTED_QUESTIONS=["How can I track my order?","How many days for refund?","How to return a product?","What payment methods are available?","How to cancel my order?","How can I contact support?"]
def chatbot_response(user_message):
    message=user_message.lower().strip()
    if not message: return "Please type your question.","normal"
    for key,ans in FAQ_DATA.items():
        if key in message: return ans,"answered"
    close=difflib.get_close_matches(message,list(FAQ_DATA.keys()),n=1,cutoff=0.35)
    if close: return FAQ_DATA[close[0]],"answered"
    if any(x in message for x in ["hi","hello","hey"]): return "Hello! I am AFXX Support AI. How can I help you today?","normal"
    if any(x in message for x in ["thanks","thank you"]): return "You're welcome! Happy to help.","normal"
    return "I could not understand your query clearly. Please click Escalate to connect with human support.","escalate"
@app.route('/')
def home(): return render_template('index.html', suggestions=SUGGESTED_QUESTIONS)
@app.route('/chat',methods=['POST'])
def chat():
    data=request.get_json() or {}; reply,status=chatbot_response(data.get('message',''))
    return jsonify({'reply':reply,'status':status,'time':datetime.now().strftime('%I:%M %p')})
@app.route('/escalate',methods=['POST'])
def escalate():
    data=request.get_json() or {}
    return jsonify({'ticket_id':'AFXX-'+datetime.now().strftime('%Y%m%d%H%M%S'),'message':'Your query has been escalated to human support. Our team will contact you soon.','user_query':data.get('message','No message')})
if __name__=='__main__': app.run(host='0.0.0.0', port=5000, debug=True)
