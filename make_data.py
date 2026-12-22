"""Reproducible, entirely fictional labeled examples."""
import csv
from pathlib import Path
ROOT=Path(__file__).parent
training = {
"Assembly": {
"Positive": ["Assembly was easy and the instructions were clear", "Easy to assemble with simple directions", "Putting it together was quick and effortless", "Great step by step assembly guide", "The panels fit together perfectly", "Setup was straightforward and simple"],
"Neutral": ["Assembly took about forty minutes", "The instructions list twelve assembly steps", "I assembled the unit using a screwdriver", "The product requires two people to assemble", "Setup is required before use", "The manual includes diagrams for assembly"],
"Negative": ["Assembly was difficult and the instructions were confusing", "Hard to assemble because the directions were unclear", "The panels would not line up during assembly", "Frustrating setup and poor instructions", "Putting it together took hours and was a nightmare", "The assembly holes did not align correctly"]},
"Durability":{
"Positive":["Very sturdy and durable even outdoors","Strong material that holds up well","Excellent quality and solid construction","The plastic has held up through heavy rain","Built to last and feels robust","No cracks after months of use"],
"Neutral":["The material is molded plastic","The frame is made of resin","The lid has two hinges","I have used this outside for one month","It is rated for outdoor use","The wall thickness is listed in the specifications"],
"Negative":["The plastic cracked after two weeks","Very flimsy material and poor durability","The hinge broke after normal use","The lid warped in the sun","The frame is weak and started bending","Poor quality construction fell apart quickly"]},
"Packaging & delivery":{
"Positive":["Delivery was fast and the packaging was excellent","Arrived quickly in perfect condition","Well packed and delivered on time","Shipping was smooth with no damage","The box arrived intact and protected","Great packaging kept the product safe"],
"Neutral":["The package arrived on Tuesday","Delivery took five days","It was shipped in two cardboard boxes","The carrier left the parcel at the door","The tracking number was provided","The package weighs twenty pounds"],
"Negative":["Arrived damaged with a crushed shipping box","Delivery was late and the package was torn","Poor packaging left the item scratched on arrival","Shipping damage ruined the product","The parcel arrived with a dent","The carton was crushed during delivery"]},
"Missing parts":{
"Positive":["All parts were included and labeled","Every screw and bolt was included","Complete hardware kit with spare parts","All components were present in the box","The accessories were included as expected and well organized","Great to have every bracket and fastener included"],
"Neutral":["The hardware kit contains eight screws","There is a separate bag of bolts","The parts list includes two brackets","Replacement parts are available online","I counted the components before setup","The accessory kit includes a handle"],
"Negative":["Missing screws and bolts in the hardware kit","The box was missing a bracket","Several parts were not included","Incomplete hardware kit with missing fasteners","A handle was missing from the package","Could not finish because components were missing"]},
"Design & usability":{
"Positive":["The design is attractive and easy to use","Great storage capacity and convenient lid","Love the color and stylish appearance","The size is perfect for my patio","Comfortable seat with thoughtful design","Easy to open and fits my space perfectly"],
"Neutral":["The box is gray and fifty inches wide","The lid opens from the top","The product comes in three colors","The storage capacity is one hundred gallons","There are two handles on the sides","The seat height is eighteen inches"],
"Negative":["The lid is hard to open and inconvenient","The design is awkward and uncomfortable","Too small for my needs and looks ugly","The handles are difficult to grip","The color is disappointing and the size is wrong","Poor usability and uncomfortable seating"]},
"General":{
"Positive":["Very happy with this purchase","Excellent product and worth every penny","Highly recommend this item","Love it and would buy again","Great value for the money","Very satisfied overall"],
"Neutral":["I bought this item last week","This is my first purchase","The price was listed on the receipt","I ordered the product online","I am writing a review of this item","The item is available at the store"],
"Negative":["Very disappointed and regret buying this","Not worth the money at all","Terrible product and would not recommend","Unhappy with this purchase","Waste of money and poor value","Overall a very bad experience"]}}
holdout = [
("Deck box","The assembly guide was confusing and the panels did not fit.","Negative","Assembly"),
("Garden shed","Easy assembly with clear instructions.","Positive","Assembly"),
("Patio chair","The manual says assembly requires two people.","Neutral","Assembly"),
("Deck box","The hinge snapped and the plastic cracked.","Negative","Durability"),
("Garden shed","The sturdy construction held up outdoors.","Positive","Durability"),
("Patio chair","The frame is molded resin.","Neutral","Durability"),
("Deck box","The delivery carton was crushed and the item arrived damaged.","Negative","Packaging & delivery"),
("Garden shed","The package arrived on Friday.","Neutral","Packaging & delivery"),
("Patio chair","Fast shipping and excellent protective packaging.","Positive","Packaging & delivery"),
("Garden shed","Two screws and a bracket were missing.","Negative","Missing parts"),
("Deck box","Every bolt and fastener was included.","Positive","Missing parts"),
("Patio chair","The kit contains six screws and two brackets.","Neutral","Missing parts"),
("Patio chair","The seat is uncomfortable and the design is awkward.","Negative","Design & usability"),
("Deck box","The size is perfect and the lid is easy to open.","Positive","Design & usability"),
("Garden shed","The product is gray and comes in two sizes.","Neutral","Design & usability"),
("Deck box","I regret this purchase and would not recommend it.","Negative","General"),
("Patio chair","Great value and I would buy it again.","Positive","General"),
("Garden shed","I purchased this item online last week.","Neutral","General"),
("Deck box","The instructions were unclear and assembly was frustrating.","Negative","Assembly"),
("Deck box","The lid warped after only a month in the sun.","Negative","Durability"),
("Garden shed","The brackets were missing from the hardware kit.","Negative","Missing parts"),
("Patio chair","The shipping box was torn when it arrived.","Negative","Packaging & delivery"),
("Deck box","Love the storage capacity and stylish design.","Positive","Design & usability"),
("Garden shed","Solid material and excellent durability.","Positive","Durability"),
("Patio chair","I love the look, but the seat feels uncomfortable.","Negative","Design & usability"),
("Deck box","Not easy to assemble despite the clear manual.","Negative","Assembly"),
("Garden shed","The product is fine, nothing special.","Neutral","General"),
("Patio chair","The parcel was late but the item arrived in perfect condition.","Neutral","Packaging & delivery"),
("Deck box","It looks fine but one hinge broke.","Negative","Durability"),
("Garden shed","Excellent product; very happy overall.","Positive","General"),
]
def write(name,header,rows):
    with open(ROOT/name,"w",encoding="utf-8",newline="") as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
write("training_reviews.csv",["review","sentiment","topic"],[(review,s,t) for t,ss in training.items() for s,reviews in ss.items() for review in reviews])
write("validation_reviews.csv",["product","review","sentiment","topic"],holdout)
write("sample_reviews.csv",["product","review"],[(p,r) for p,r,s,t in holdout])
