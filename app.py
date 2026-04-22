from flask import Flask, render_template, request, redirect, url_for
import json
import datetime
from classes_expense_tracker import get_balance, set_budget 

app = Flask(__name__)

# ==========================================
# 1. Η ΔΙΚΗ ΣΟΥ ΚΛΑΣΗ ΚΑΙ ΣΥΝΑΡΤΗΣΗ
# ==========================================
class Expenses:
    def __init__(self, title, amount, category):
        self.title = title
        self.amount = amount
        self.category = category
        
    def get_title(self): return self.title
    def get_amount(self): return self.amount
    def get_category(self): return self.category
    def get_date(self):
        self.date = datetime.date.today().strftime("%d/%m/%Y")
        return self.date

def add_expense(exp: Expenses):
    in_title = exp.get_title()
    in_amount = exp.get_amount()
    in_category = exp.get_category()
    in_date = exp.get_date()
    new_expense = {
        "Τίτλος": in_title,
        "Ποσό": in_amount,
        "Κατηγορία": in_category,
        "Ημερομηνία συναλλαγής": in_date
    }
    expenses = []
    try:
        # Αφαιρούμε από το υπόλοιπο το ποσό του εξόδου που προστέθηκε  
        budget=get_balance()
        set_budget(budget-in_amount)
        with open("expenses.json", "r", encoding="utf-8") as f:
            expenses = json.load(f)
    except FileNotFoundError:
        pass
    except json.JSONDecodeError:
        pass
        
    expenses.append(new_expense)   # προσθετουμε το νέο έξοδο
    with open("expenses.json", "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=4)
        print("Το έξοδο προστέθηκε")

def delete_expense(expense_index):
    expenses=[]
    try:
        with open("expenses.json","r",encoding="utf-8") as f:
            expenses=json.load(f)
    except FileNotFoundError:
        print("Το αρχείο expenses.json δεν υπάρχει.")
        return
    except json.JSONDecodeError:
        print("Το αρχείο είναι άδειο ή δεν έχει σωστή μορφή JSON.")
        return
    try:
        # Προσθέτουμε στο υπόλοιπο το ποσό του εξόδου που διαγράφηκε  
        amount = float(expenses[expense_index-1]["Ποσό"])
        budget=get_balance()
        set_budget(budget+amount)
        expenses.pop(expense_index-1) # αφαιρούμε το έξοδο από τη λίστα
        with open("expenses.json","w",encoding="utf-8") as f:
            json.dump(expenses,f,ensure_ascii=False, indent=4)
            print(f"Το έξοδο {expense_index} διαγράφηκε!")
    except IndexError:
        print(f"Σφάλμα: Δεν βρέθηκε έξοδο στη θέση {expense_index}.")
        
def get_total_amount():
    try:
        with open("expenses.json","r",encoding="utf-8") as f:
            expenses=json.load(f)
            total_amount=0
            for x in expenses:
                total_amount+=float(x['Ποσό'])
            return total_amount
    except FileNotFoundError:
        print("Το αρχείο expenses.json δεν υπάρχει.")
        return 0
    except json.JSONDecodeError:
        print("Το αρχείο είναι άδειο ή δεν έχει σωστή μορφή JSON.")
        return 0

def normalize_text(text):
    # Πίνακας με όλα τα τονισμένα γράμματα και τα αντίστοιχα άτονα
    # Πρέπει να έχουν ακριβώς το ίδιο πλήθος χαρακτήρων!
    accents = str.maketrans(
        'άέήίόύώϊϋΐΰΆΈΉΊΌΎΏΪΫ', 
        'αεηιουωιυιυΑΕΗΙΟΥΩΙΥ'
    )
    
    # 1. Αντικαθιστούμε τους τόνους
    clean_text = text.translate(accents)
    
    # 2. Τα μετατρέπουμε όλα σε μικρά γράμματα (lower) και τα επιστρέφουμε
    return clean_text.lower()

def search_category(in_category):
    try:
        matched = []
        # Βάλαμε το encoding="utf-8" για να διαβάζει τα ελληνικά της αναζήτησης!
        with open("expenses.json", "r", encoding="utf-8") as f:
            expenses = json.load(f)
            
            # Χρησιμοποιούμε τη δική σου normalize_text
            search_term = normalize_text(in_category)
            
            for x in expenses:
                file_category = normalize_text(x['Κατηγορία'])
                if search_term == file_category:
                    matched.append(x)
                    
        # Επιστρέφουμε ΠΑΝΤΑ τη λίστα! Αν δεν βρει τίποτα, θα επιστρέψει []
        return matched
        
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def search_date(in_day,in_month,in_year):
    
    try:
        matched=[]
        expenses=[]
        with open("expenses.json","r",encoding="utf-8") as f:
            expenses=json.load(f)
            for x in expenses:
                hmerominia=x["Ημερομηνία συναλλαγής"]
                kommatia=hmerominia.split('/')
                mera = kommatia[0]
                minas = kommatia[1]
                xronos = kommatia[2]
                
                is_match=True # Ξεκινάμε υποθέτοντας ότι το έξοδο ταιριάζει
                
                if in_day and in_day!=mera:
                    is_match=False
                if in_month and in_month!=minas:
                    is_match=False
                if in_year and in_year!=xronos:
                    is_match=False
                   
                if is_match:
                    matched.append(x)
            return matched
    except (FileNotFoundError, json.JSONDecodeError):
        # Επιστρέφουμε ΠΑΝΤΑ λίστα για να μην κρασάρει το Flask!
      return []
  
def edit_expense(expense_index,in_title,in_amount,in_category):
    try:
        with open("expenses.json","r",encoding="utf-8") as f:
            expenses=json.load(f)
            
            if in_title!="":
                expenses[expense_index]["Τίτλος"]=in_title
                
            if in_amount!="":
                # Ενημέρωση υπολοίπου κατά την επεξεργασία!
                old_amount=expenses[expense_index]["Ποσό"]
                new_amount=float(in_amount)
                budget = get_balance()
                set_budget(budget+old_amount-new_amount) # σετάρουμε το νέο budget(προσθέτουμε την διαφορά της παλιάς με την καινούρια τιμή)
                
            if in_category!="":
                expenses[expense_index]["Κατηγορία"]=in_category
                
        with open("expenses.json","w",encoding="utf-8") as f:
            json.dump(expenses,f,ensure_ascii=False, indent=4)
        return True # Επιστρέφουμε True αν όλα πήγαν τέλεια
            
            
    except FileNotFoundError:
        return False # Επιστρέφουμε False αν κάτι πάει στραβά
    
# ==========================================
# 2. ΟΙ ΔΙΑΔΡΟΜΕΣ ΤΟΥ FLASK (ROUTES)
# ==========================================
@app.route('/')
def home():
    expenses = []
    
    # 1. Το Flask διαβάζει το JSON ΜΟΝΟ για να πάρει τη λίστα για τον πίνακα
    try:
        with open("expenses.json", "r", encoding="utf-8") as f:
            expenses = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        pass 
        
    # 2. Η ΔΙΚΗ ΣΟΥ συνάρτηση αναλαμβάνει να βρει το σύνολο!
    total_amount = get_total_amount()
    current_balance = get_balance() # Προσθήκη Υπολοίπου
    
    # 3. Τα στέλνουμε όλα στο HTML
    return render_template('index.html', all_expenses=expenses, total=total_amount,balance=current_balance)

# ΕΔΩ ΓΙΝΕΤΑΙ Η ΜΑΓΕΙΑ!
@app.route('/add', methods=['POST'])
def add():
    # 1. Πιάνουμε τα δεδομένα από τα <input> της HTML φόρμας
    in_title = request.form.get('title')
    in_amount = float(request.form.get('amount'))
    in_category = request.form.get('category')
    
    # 2. Χρησιμοποιούμε τη ΔΙΚΗ ΣΟΥ κλάση για να φτιάξουμε το αντικείμενο
    new_exp = Expenses(in_title, in_amount, in_category)
    
    # 3. Χρησιμοποιούμε τη ΔΙΚΗ ΣΟΥ συνάρτηση για να το σώσουμε!
    add_expense(new_exp)
    
    # 4. Επιστρέφουμε στην αρχική σελίδα για να δούμε το αποτέλεσμα
    return redirect(url_for('home'))


# 2. Η ΝΕΑ ΔΙΑΔΡΟΜΗ FLASK ΓΙΑ ΤΗ ΔΙΑΓΡΑΦΗ
# Το <int:idx> σημαίνει ότι η διεύθυνση θα δέχεται έναν αριθμό (π.χ. /delete/1)
@app.route('/delete/<int:idx>')
def delete(idx):
    # Καλούμε τη δική σου συνάρτηση και της δίνουμε τον αριθμό
    delete_expense(idx)
    
    # Ανακατεύθυνση στην αρχική σελίδα για να δούμε τον ανανεωμένο πίνακα
    return redirect(url_for('home'))

# Η ΝΕΑ ΔΙΑΔΡΟΜΗ ΓΙΑ ΕΝΗΜΕΡΩΣΗ ΤΟΥ ΥΠΟΛΟΙΠΟΥ ΑΠΟ ΤΗΝ ΟΘΟΝΗ
@app.route('/update_budget', methods=['POST'])
def update_budget():
    new_budget = request.form.get("new_budget")
    if new_budget:
        set_budget(float(new_budget))
    return redirect(url_for('home'))

# 3. Η ΝΕΑ ΔΙΑΔΡΟΜΗ FLASK ΓΙΑ ΤΗΝ ΕΠΙΣΤΡΟΦΗ ΣΥΝΟΛΟΥ
@app.route('/get_total')
def get_total():
    total = get_total_amount()
    
    return f"<h1>Συνολικά Έξοδα</h1><p>Το συνολικό ποσό που έχεις ξοδέψει είναι: <b>{total} €</b></p>"

@app.route('/search',methods=['POST'])
def search():
    
    # 1. "Τραβάμε" τη λέξη από τη φόρμα του HTML
    category = request.form.get('searched_category')
    
    matched_expenses=search_category(category)
    
    search_total=0
    for x in matched_expenses:
        search_total+=x['Ποσό']
        
    current_balance = get_balance() # Το περνάμε και στην αναζήτηση
    
    # 3. Στέλνουμε στο index.html μόνο τα αποτελέσματα και το νέο τους σύνολο
    return render_template('index.html', all_expenses=matched_expenses, total=search_total, balance=current_balance)

@app.route('/search_day_month_year',methods=['POST'])
def search_day_month_year():
    
    in_day=request.form.get("day")
    in_month=request.form.get("month")
    in_year=request.form.get("year")
    
    # Προσθέτουμε το μηδενικό μπροστά αν κάποιος γράψει μονοψήφιο αριθμό (π.χ. 5 -> 05)
    if in_day: 
        in_day = in_day.zfill(2)
    if in_month: 
        in_month = in_month.zfill(2)
    
    # 1. Αποθηκεύουμε τα αποτελέσματα της αναζήτησης σε μια μεταβλητή
    matched_expenses=search_date(in_day,in_month,in_year)
    
    # 2. Υπολογίζουμε το συνολικό ποσό ΜΟΝΟ για τα έξοδα που βρέθηκαν
    search_total = 0
    for x in matched_expenses:
        search_total += x['Ποσό']
        
    current_balance = get_balance() # Το περνάμε και στην αναζήτηση
        
    # 3. Επιστρέφουμε το index.html με τα νέα, φιλτραρισμένα δεδομένα!
    return render_template('index.html', all_expenses=matched_expenses, total=search_total, balance=current_balance)
    
@app.route('/edit_expense/<int:expense_index>',methods=['POST'])   
def edit(expense_index):
    in_title=request.form.get("title")
    in_amount=request.form.get("amount")
    in_category=request.form.get("category")
    
    # Προσοχή: Αν στο HTML χρησιμοποιείς το {{ loop.index }} που ξεκινάει από το 1,
    # πρέπει να αφαιρέσουμε 1 γιατί η λίστα στην Python ξεκινάει από το 0!
    idx=expense_index - 1
    
    edit_expense(idx,in_title,in_amount,in_category)

    return redirect(url_for('home'))

@app.route('/edit_page/<int:expense_index>')
def edit_page(expense_index):
    # Ανοίγει το αρχείο edit.html και του περνάει το νούμερο της γραμμής
    return render_template('edit.html', expense_index=expense_index)


    
    

if __name__ == "__main__":
    app.run(debug=True)