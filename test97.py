dict1={"india":"0091","australia":"0292","china":"0956"}
county=input("enter country name")
if county in dict1:
    print("country code for",county,"is",dict1[county])
else:
    print("country invalid")