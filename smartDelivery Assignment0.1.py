


class DeliverAddress: #كلاس بحيث اقدر ادخل جواه كل ال objects الخاصه بالتوصيل
    def __init__(self, street, city, BuildingNumber):
        self.street = street
        self.city = city
        self.BuildingNumber = BuildingNumber
    def get_full_address(self):
        return f'{self.street} {self.city} {self.BuildingNumber}'
'''impot a copy of the address'''
import copy
address1 = DeliverAddress("abdoStreet", "obour","7904")
address2 = copy.copy(address1)
address2.city = "cairo"
'''print(address2.get_full_address())'''  #تجربه مش اكتر



class Shipment:
    def __init__(self,trackingNumber,Description,weight,DeliveryFee,DestionationAddress):
        self.__trackingNumber = trackingNumber
        self.__Description = Description
        self.__weight = weight
        self.__DeliveryFee = DeliveryFee
        self.__DestionationAddress = DestionationAddress
    @property
    def trackingNumber(self):
        return self.__trackingNumber
    @property
    def Description(self):
        return self.__Description
    @Description.setter
    def Description(self,new_Description):
        if not new_Description.strip() == "":
            print("Description can't be empty")
            return
        self.Description = new_Description
    @property
    def weight(self):
        return self.__weight
    @weight.setter
    def weight(self,new_weight):
        if new_weight <= 0:
            print("Weight must be greater than 0")
            return
        self.weight = new_weight
    @property
    def DeliveryFee(self):
        return self.__DeliveryFee
    @DeliveryFee.setter
    def DeliveryFee(self,new_DeliveryFee):
        if DeliveryFee == 0:
            print("Delivery Fee Is Free :)")
        self.DeliveryFee = new_DeliveryFee
    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.__DeliveryFee = newFee
        else:
            print("Invalid Delivery Fee ")
    @property
    def DestionationAddress(self):
        return self.__DestionationAddress

    @DestionationAddress.setter
    def DestionationAddress(self,new_DestionationAddress):
        if not isinstance(new_DestionationAddress, DeliverAddress): # بحيث اضمن انه يكون نفس type deliveradd مش حاجه تانيه
            raise TypeError("Destionation Address must be a DeliveryAddress object")
        self.__DestionationAddress = new_DestionationAddress
    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.weight * 5)

    def printShipment(self):
        print(f'Tracking Number: {self.trackingNumber}')
        print(f'Description: {self.Description}')
        print(f'Weight: {self.weight}')
        print(f'Delivery Fee: {self.DeliveryFee}')
        print(f'Destionation Address: {self.DestionationAddress.get_full_address()}')
        print(f'Estimated Cost: {self.EstimatedCost}')

'''shipment1= shipment(554 , "sweetpants" , 2 ,75 , address1)'''

'''shipment1.printShipment()'''


class DeliveryCenter:
    def __init__(self): #دا عشان اقدر اعمل ليست فاضيه
        self.__shipments = []

    def add_shipment(self,shipment):
        if len(self.__shipments) < 10 and isinstance(shipment, Shipment):
          self.__shipments.append(shipment)
          return True
        else:
          return False

    def __getitem__(self, index):
         if 0 <= index < len(self.__shipments):
              return self.__shipments[index]
         else:
             return None
    def __setitem__(self, index, shipment):
        if 0 <= index < len(self.__shipments) and isinstance(shipment, shipment):
            self.__shipments[index] = shipment


'''main program'''  #دا اللي بيربط كل ال classes اللي انا عملتها وبيخلي اليوزر يدخل ال input ويشغل ال classes
center = DeliveryCenter()
for i in range(3):
 print(f"Enter shipment number: {i+1}")
 trackingNumber = input("Enter tracking number: ")
 description = input("Enter description: ")
 weight = float(input("Enter weight: "))
 deliveryFee = float(input("Enter delivery fee: "))
 city = input("Enter city: ")
 street = input("Enter street address: ")
 buildingNumber = int(input("Enter building number: "))
 destinationAddress = DeliverAddress(city, street, buildingNumber)
 shipment = Shipment(trackingNumber, description, weight, deliveryFee, destinationAddress)
 center.add_shipment(shipment)
for i in range(3):
    print(f"\nShipment number: {i+1}")       #خطوه تنظيميه عشان قبل كل شحنه يكون رقمها متكونش بتبدء بالتراك نمبر
    center[i].printShipment()


#tracking code البحث عن اي شحنه باستخدام التراك كود
searchCode= input("\nEnter tracking code:")

found=False

for i in range(3):
    if center[i] is not None and center[i].trackingNumber == searchCode:
        center[i].printShipment()
        found=True
        break
if not found:
    print("shipment not found or invalid code")