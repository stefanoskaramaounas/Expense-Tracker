# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 19:26:12 2026

@author: karam
"""
import json
import datetime



class Expenses:
    def __init__(self,title,amount,category):
        self.title=title
        self.amount=amount
        self.category=category
        
    def get_title(self):
        return self.title
    def get_amount(self):
        return self.amount
    def get_category(self):
        return self.category
    def get_date(self):
        self.date=datetime.date.today().strftime("%d/%m/%Y")
        return self.date
    

    
def get_balance(): # Επιστρέφει το υπόλοιπο
    try:
        with open("balance.json","r",encoding="utf-8") as f:
            balance=json.load(f)
            return float(balance)
    except FileNotFoundError:
        print("Το αρχείο balance.json δεν υπάρχει.")
        return 0.0
    
def set_budget(in_balance): # Σετάρει το υπόλοιπο
    try:
        with open("balance.json","w",encoding="utf-8") as f:
            json.dump(in_balance,f,ensure_ascii=False, indent=4)
    except FileNotFoundError:
        print("Το αρχείο balance.json δεν υπάρχει.")
        return    
    
            
        
def add_expense(exp:Expenses):
    in_title=exp.get_title()
    in_amount = float(exp.get_amount())
    in_category=exp.get_category()
    in_date=exp.get_date()
    new_expense={"Τίτλος":in_title,
                 "Ποσό":in_amount,
                 "Κατηγορία":in_category,
                 "Ημερομηνία συναλλαγής":in_date
        }
    expenses=[]
    try:
        # Αφαιρούμε από το υπόλοιπο το ποσό του εξόδου που προστέθηκε  
        budget=get_balance()
        set_budget(budget-in_amount)
        
        with open("expenses.json","r",encoding="utf-8") as f:
            expenses=json.load(f)
    except FileNotFoundError:
        print("Το αρχείο expenses.json δεν υπάρχει.")
    except json.JSONDecodeError:
        print("Το αρχείο είναι άδειο ή δεν έχει σωστή μορφή JSON.")
        
    expenses.append(new_expense)   # προσθετουμε το νέο έξοδο
    with open("expenses.json","w",encoding="utf-8") as f:
        json.dump(expenses,f,ensure_ascii=False, indent=4)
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
        
def get_all_expenses():
    expenses=[]
    try:
        with open("expenses.json","r",encoding="utf-8") as f:
            expenses=json.load(f)
            for x in expenses:
                print(f" Τίτλος : {x['Τίτλος']}\n Ποσό : {x['Ποσό']} \n Κατηγορία : {x['Κατηγορία']} \n Ημερομηνία : {x['Ημερονηνία συναλλαγής']} ")
                print("\n")
    except FileNotFoundError:
        print("Το αρχείο expenses.json δεν υπάρχει.")
        return
    except json.JSONDecodeError:
        print("Το αρχείο είναι άδειο ή δεν έχει σωστή μορφή JSON.")
        return
        
def get_total_amount():
    try:
        with open("expenses.json","r",encoding="utf-8") as f:
            expenses=json.load(f)
            total_amount=0
            for x in expenses:
                total_amount+=x['Ποσό']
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
        matched=[]
        with open("expenses.json","r",encoding="utf-8") as f:
            expenses=json.load(f)
            # Καθαρίζουμε τον όρο που έψαξε ο χρήστης ΜΙΑ φορά εδώ 
            search_term=normalize_text(in_category)
            for x in expenses:
                # Καθαρίζουμε την κατηγορία του κάθε εξόδου
                file_category=normalize_text(x['Κατηγορία'])
                # Τώρα συγκρίνουμε μήλα με μήλα (π.χ. "σουπερ μαρκετ" == "σουπερ μαρκετ")
                if search_term==file_category:
                    matched.append(x)
            if matched!=[]:
                return matched
            else:
                print(f"Η κατηγορία {in_category} δεν βρέθηκε.")
                            
    except FileNotFoundError:
        print("Το αρχείο expenses.json δεν υπάρχει.")
        return []
    except json.JSONDecodeError:
        print("Το αρχείο είναι άδειο ή δεν έχει σωστή μορφή JSON.")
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
                expenses[expense_index]["Ποσό"]=float(in_amount)
                
            if in_category!="":
                expenses[expense_index]["Κατηγορία"]=in_category
                
        with open("expenses.json","w",encoding="utf-8") as f:
            json.dump(expenses,f,ensure_ascii=False, indent=4)
        return True # Επιστρέφουμε True αν όλα πήγαν τέλεια
            
            
    except FileNotFoundError:
        return False # Επιστρέφουμε False αν κάτι πάει στραβά
    

            
                
                
                
            
                            
                    
        
            
            
        
    
#exp_1=Expenses("λάπτοπ", 800, "ηλεκτρονικά")
#exp_2=Expenses("κινητό", 350, "ηλεκτρονικά")
#exp_3=Expenses("t-shirt", 30, "ρούχα")

#add_expense(exp_3)
#delete_expense(2)
#get_all_expenses()

#print(search_category("ΗλεΚτροΝικΑ"))
        
    

        

