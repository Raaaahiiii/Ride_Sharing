from ride import Ride,RideRequest,RideMatching,RideSharing
from users import Rider,Driver 
from vehicle import Car,Bike

take_me_home = RideSharing("Take Me Home")
rahim= Rider("Rahim Uddin","rahim@gmail.com",1234,"Magura",1200)
take_me_home.add_rider(rahim)

karim= Driver("Karim Uddin","karim@gmail.com",1567,"Gulshan")
take_me_home.add_driver(karim)

rahim.request_ride(take_me_home,"Uttara","car")
karim.reach_destination(rahim.current_ride)
rahim.show_current_ride()
print(f"Rahim's wallet: {rahim.wallet}")
print(f"Karim's wallet: {karim.wallet}")