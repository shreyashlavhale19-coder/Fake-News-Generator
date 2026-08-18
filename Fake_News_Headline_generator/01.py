# import random 
import random
# create subjects 
subjects=[
        "Shreyash",
        "Virat",
        "Doni",
        "Shahrukh Khan" ,
        "Modi",
        "Ashwarya Roy",
        "Vaibhav",
        "karan",
        "Dogs",
        "Lion",
        "Melodi Ji"
         ]
# actions 
actions=[
        "launches",
        "dances with",
        "Runing",
        "eats",
        "declear war on ",
        "celibrates",
        "cry like baby",
        "dance without music",
        "walk like robot",
        "laugh louldly for no reason ",
        "dance like nobady is watching"
        ]
place_or_things=[
                "at Red Fort",
                "in Mumbai local Train",
                "inside a Dy Patil Hospital",
                "in frant of Dy Patil College",
                "in Sant Tukaram Nager Metro-station",
                "in frant of Shanivar-wada",
                "in budhwar_peth",
                "during IPL Match",
                "at India Gate"
                ]
temp=True
while temp :
    subject=random.choice(subjects)
    action=random.choice(actions)
    place=random.choice(place_or_things)

    sentance = subject +" "+ action+" "+place+"."
    print("\n"+"Headline : "+sentance)

    user_input=input("\n Do you want another headline ? (Yes/No) : ").strip()   # strip() extra spaces la remove karayche kam karte 
                                                                                # lstrip() left side chaya spaces la remove karate 
                                                                                # rstrip() right side chaya spaces la remove karte 
    user_input=user_input.lower()
    
    if(user_input=="yes"):
         temp=True
        
    elif(user_input=="no"):
         temp=False
         print("\nThank You using the fake News Generator  !...")
    else:
         print("\nInvalid Input")
         break
         
               

