from flask import Flask, render_template, request

class Card:
  def __init__(self, name, expansion):
    self.name = name
    self.expansion = expansion
    self.image_url = f'https://dominionrandomizer.com/img/cards/{expansion.lower()}/{expansion.lower()}_{name.lower().replace(" ", "")}.jpg'
    
cards = []
cards.append(Card('Cache', 'Hinterlands'))  
cards.append(Card('Crossroads', 'Hinterlands'))
cards.append(Card('Develop', 'Hinterlands'))
cards.append(Card('Haggler', 'Hinterlands'))
cards.append(Card('Jack of all Trades', 'Hinterlands'))
cards.append(Card('Margrave', 'Hinterlands'))
cards.append(Card('Nomad Camp', 'Hinterlands'))
cards.append(Card('Oasis', 'Hinterlands'))
cards.append(Card('Spice Merchant', 'Hinterlands'))
cards.append(Card('Stables', 'Hinterlands'))



app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
  """ expansion1 = None
  expansion2 = None """
  expansion1 = request.form.get('expansion1')
  expansion2 = request.form.get('expansion2')
  
  if request.method == 'POST':
    # "expansion1" and "expansion2" match the 'name' attribute in our HTML <select> tags
    expansion1 = request.form.get('expansion1')
    expansion2 = request.form.get('expansion2')
  
  # 10 items = 2 rows of 5
  return render_template('index.html', 
    cards=cards,
    expansion1=expansion1, 
    expansion2=expansion2
  )


@app.route("/<expansion>")
def kingdoms(expansion):
  return f'{expansion}'


if __name__ == '__main__':
  app.run(debug=True)
    