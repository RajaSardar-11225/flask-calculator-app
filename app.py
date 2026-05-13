from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])

def home():
    add = ""
    sub = ""
    mul = ""
    division = ""
    error = ""

    if(request.method=="POST"):
        try:
            b = int(request.form["num1"])        
            c = int(request.form["num2"])
            add = b+c
            sub = b-c
            mul = b*c
            division = b/c
        except ZeroDivisionError:
            error = "Can not devide by zero"

        except ValueError:
            error = "Please enter Valid Number"

        except Exception:
            error = "something went wrong...please try after some time"        

    return render_template("index.html", add_answer = add, sub_answer = sub, mul_answer = mul, div_answer = division, error_statement = error)

if(__name__)=="__main__":
    app.run(debug=True)           