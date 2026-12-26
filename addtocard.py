print(                        "***welcome to my online shop***")

cloths=[[1,'Tshirt',400],[2,'shirt',700],[3,'Pant',800],[4,'Jacket',500],[5,'blezer',1200]]
footwear=[[1,'shoes',1500],[2,'sandal',850],[3,'sleeper',500],[4,'crocs',1500],[5,'shoes',1500]]
electronics=[[1,'earphones',250],[2,'headphones',1500],[3,'smart watch',3000],[4,'speaker',2500]]

card=[]

while True:
    print("1.PRODUCTS \n2.ADD TO CARD \n3.REMOVE TO CARD \n4.VIEW CARD \n5.TOTAL AMOUNT \n6.EXIT")
    user1=int(input("                        =======choose your option=======:"))
    match user1:
        case 1:
            print("1.CLOTHS \n2.FOOTWEAR \n3.ELECTRONICS")
            user2=int(input("                        =======Select Your Category=======:"))
            match user2:
                case 1:
                    for i in range(0,len(cloths),1):
                        print(cloths[i])
                        
                case 2:
                    for i in range(0,len(footwear),1):
                        print(footwear[i])
                        
                case 3:
                    for i in range(0,len(electronics),1):
                        print(electronics[i])
                case _:
                    print("                        **invalid category**")
                        
                        
                        
        case 2:
            
            print("1.CLOTHS \n2.FOOTWEAR \n3.ELECTRONICS")
            
            category=int(input("                        =======select your category=======:"))
            user3=int(input("                        =======enter your product id=======:"))

            if category==1:
                for i in range(0,len(cloths),1):
                    if cloths[i][0]==user3:
                        card.append(cloths[i])
                        print("                        **product added to card**")
                        break
                else:
                    print("product not found")
            elif category==2:
                for i in range(0,len(footwear),1):
                    if footwear[i][0]==user3:
                        card.append(footwear[i])
                        print("                        **product added to card**")
                        break
                else:
                    print("product not found")
                      
                        
            elif category==3:
                for i in range(0,len(electronics),1):
                    if electronics[i][0]==user3:
                        card.append(electronics[i])
                        print("                            **product added to card**")
                        break
                else:
                    print("product not found")

            else:
                  print("invalid category")


                  
                  
        case 3:
            user4=int(input("                        =======enter product id for remove product from add to card=======:"))
            for i in range(0,len(card),1):
                if card[i][0]==user4:
                    card.remove(card[i])
                else:
                    print("                        **invalid product no.**")
            print("                       **your card remove**")    
        case 4:
            for i in range(0,len(card),1):
                print("                        **YOUR CARD LIST**:",card[i])
        case 5:
            total=0
            for i in range(0,len(card),1):
                total=total+card[i][2]
            print("                        **total bill**:",'$',total)
        case 6:
            print("                        Thank you for shopping with us!!!!!")
            break
        case _:
            print("=================invalid syntax=================")
            
                               
                                                                          
                                                                          
