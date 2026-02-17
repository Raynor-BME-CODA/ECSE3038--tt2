persons=[
    {
        "name":"phillip",
        "dob":"2004-12-12",
        "fav_color":"red"
    },

    {
        "name":"jim",
        "dob":"2004-12-13",
        "fav_color":"blue"
    }

]

for person in persons:
    print(person["name"] +"'s fav colour is "+ person["fav_color"])