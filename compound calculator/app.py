from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import io
import base64   

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        initial_deposit = float(request.form['initial_deposit'])
        interest = float(request.form['interest_rate']) / 100
        contribution = float(request.form['contribution'])
        compounding_type = request.form['compounding_type']
        time_period_years = int(request.form['time_period_years'])

        n = 12 if compounding_type == 'monthly' else 1

        total_amount = initial_deposit * (1 + interest / n) ** (n * time_period_years)
        total_contributions = contribution * ((1 + interest / n) ** (n * time_period_years) - 1) / (interest / n)
        final_amount_with_interest = total_amount + total_contributions
        total_contributions_without_interest = initial_deposit + contribution * time_period_years * n
        difference = final_amount_with_interest - total_contributions_without_interest

        amount_with_interest = []
        amount_without_interest = []
        years = list(range(time_period_years + 1))
        for year in years:
            year_total_amount = initial_deposit * (1 + interest / n) ** (n * year)
            year_total_contributions = contribution * ((1 + interest / n) ** (n * year) - 1) / (interest / n)
            year_total_contributions_without_interest = initial_deposit + contribution * year * n
            amount_with_interest.append(year_total_amount + year_total_contributions)
            amount_without_interest.append(year_total_contributions_without_interest)
        plt.figure(figsize=(10, 5))
        plt.plot(years, amount_with_interest, label='With Interest', marker='o')
        plt.plot(years, amount_without_interest, label='Without Interest', marker='o')
        plt.title('Compound Interest Over Time Comparison')
        plt.xlabel('Years')
        plt.ylabel('Amount ($)')
        plt.legend()
        plt.grid(True)

        img = io.BytesIO()
        plt.savefig(img, format='png')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()
        return render_template('result.html', final_amount=final_amount_with_interest, difference=difference, plot_url=plot_url)
    
        pass
    else:
        return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
