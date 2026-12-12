

class DeliverAddress: #كلاس بحيث اقدر ادخل جواه كل ال objects الخاصه بالتوصيل
    def __init__(self, street, city, BuildingNumber):
        self.street = street
        self.city = city
        self.BuildingNumber = BuildingNumber
    def get_full_address(self):
        return f'{self.street} {self.city} {self.BuildingNumber}'

#####################################Shipment(SuperClass)#######################################################

class Shipment: #Super class
    def __init__(self,trackingNumber,Description,weight,DeliveryFee,DestinationAddress):
        self.__trackingNumber = trackingNumber #private(Encapsulation)
        self.Description = Description
        self.weight = weight
        self.DeliveryFee = DeliveryFee
        self.DestinationAddress = DestinationAddress

    @property
    def trackingNumber(self):
        return self.__trackingNumber
    @property
    def Description(self):
        return self.__Description
    @Description.setter
    def Description(self,value):
     if value.strip() == "":
         raise ValueError("Description cannot be empty")
     self.__Description = value


    @property
    def weight(self):
        return self.__weight
    @weight.setter
    def weight(self,value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0")
        self.__weight = value

    @property
    def DeliveryFee(self):
        return self.__DeliveryFee
    @DeliveryFee.setter
    def DeliveryFee(self,value):
        if value <= 0:
            raise ValueError("Delivery Fee cannot be negative :)")
        self.__DeliveryFee = value

    def UpdateDeliveryFee(self, value):
            self.DeliveryFee = value


    @property
    def DestinationAddress(self):
        return self.__DestinationAddress

    @DestinationAddress.setter
    def DestinationAddress(self,value):
        if not isinstance(value, DeliverAddress): # بحيث اضمن انه يكون نفس type deliveradd مش حاجه تانيه
            raise ValueError("Destination Address must be a DeliveryAddress object")
        self.__DestinationAddress = value

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.weight * 5)

    def printShipment(self):
        print(f"Tracking Code : {self.trackingNumber}")
        print(f"Description   : {self.Description}")
        print(f"Weight        : {self.weight} KG")
        print(f"Delivery Fee  : {self.DeliveryFee} EGP")

############################################StandardShipmentClass##############################################
class StandardShipment(Shipment):
    def printShipment(self):
        print("\nStandard Shipment")
        super().printShipment() #polymorphism
        print(f"Estimated Cost: {self.EstimatedCost} EGP")
#Express
class ExpressShipment(Shipment): #inhertance
    def __init__(self, trackingNumber, description, weight, DeliveryFee, DestinationAddress,ExtraFee):
      super().__init__(trackingNumber, description, weight, DeliveryFee, DestinationAddress)
      self.ExtraFee = ExtraFee
    @property
    def ExtraFee(self):
        return self.__ExtraFee

    @ExtraFee.setter
    def ExtraFee(self,value):
        if value < 0:
            raise ValueError("ExtraFee must be positive")
        self.__ExtraFee = value

    @property
    def EstimatedCost(self): #polymorphism (overriding)
        return super().EstimatedCost + self.ExtraFee

    def printShipment(self):
        print("\nExpress Shipment")
        super().printShipment()
        print(f"ExtraFee : {self.ExtraFee} EGP")
        print(f"Estimated Cost: {self.EstimatedCost} EGP")


#################################################International###################################################
class InternationalShipment(Shipment): #Inheritance
    def __init__(self, trackingNumber, description, weight, DeliveryFee, DestinationAddress,DestinationCountry,CustomFee):
      super().__init__(trackingNumber, description, weight, DeliveryFee, DestinationAddress)
      self.DestinationCountry = DestinationCountry
      self.CustomFee = CustomFee

    @property
    def CustomFee(self):
        return self.__CustomFee

    @CustomFee.setter
    def CustomFee(self,value):
        if value < 0:
            raise ValueError("CustomFee must be positive")
        self.__CustomFee = value
    @property
    def EstimatedCost(self):
        return super().EstimatedCost + self.CustomFee
    @property
    def DestinationCountry(self):
        return self.__DestinationCountry
    @DestinationCountry.setter
    def DestinationCountry(self,value):
        if value is None or value.strip() == "":
            raise ValueError("Destination Country cannot be empty or whitespace")
        self.__DestinationCountry = value

    def printShipment(self):
        print("\nInternational Shipment")
        super().printShipment()
        print(f"Destination Country : {self.DestinationCountry} ")
        print(f"CustomFee : {self.CustomFee} EGP")
        print(f"Estimated Cost: {self.EstimatedCost} EGP")

##############################################DeliveryCenterClass#################################################

class DeliveryCenter:
    def __init__(self,Center_Name): #دا عشان اقدر اعمل ليست فاضيه
        self.__shipments = []
        self.Center_Name = Center_Name
    def add_shipment(self,shipment):
        if len(self.__shipments) < 20 and isinstance(shipment, Shipment):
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
        if 0 <= index < len(self.__shipments) and isinstance(shipment, Shipment):
            self.__shipments[index] = shipment

    def printShipments(self):
        print(f"Delivery Center: {self.Center_Name}")

        for shipment in self.__shipments:
            shipment.printShipment()

    def remove__Shipment(self,trackingNumber):
        for shipment in self.__shipments:
            if shipment.trackingNumber == trackingNumber:
                self.__shipments.remove(shipment)
                return True

        return False

'''main program'''  #دا اللي بيربط كل ال classes اللي انا عملتها وبيخلي اليوزر يدخل ال input ويشغل ال classes
#####################################StandardShipment Input#####################################################
Center_Name= input("Enter Center Name: ")
center = DeliveryCenter(Center_Name)
tracking_number = input("Enter tracking number: ")
description = input("Enter description: ")
weight = float(input("Enter weight: "))
delivery_fee = float(input("Enter delivery fee: "))
street = input("Enter street: ")
city = input("Enter city: ")
building_number = int(input("Enter building number: "))
address1 = DeliverAddress(street, city, building_number)
shipment1 = StandardShipment(tracking_number, description, weight, delivery_fee, address1)
center.add_shipment(shipment1)


#Express Shipment
tracking_number = input("Enter tracking number: ")
description = input("Enter description: ")
weight = float(input("Enter weight: "))
delivery_fee = float(input("Enter delivery fee: "))
street = input("Enter street: ")
city = input("Enter city: ")
building_number = int(input("Enter building number: "))
ExtraFee = float(input("Enter extra fee: "))
address2= DeliverAddress(street, city, building_number)
shipment2 = ExpressShipment(tracking_number, description, weight, delivery_fee, address2,ExtraFee)
center.add_shipment(shipment2)

#internationalshipment
tracking_number = input("Enter tracking number: ")
description = input("Enter description: ")
weight = float(input("Enter weight: "))
delivery_fee = float(input("Enter delivery fee: "))
DestinationCountry = input("Enter Destination Country: ")
CustomFee = float(input("Enter CustomFee: "))
street = input("Enter street: ")
city = input("Enter city: ")
building_number = int(input("Enter building number: "))
address3= DeliverAddress(street, city, building_number)
shipment3= InternationalShipment(tracking_number, description, weight, delivery_fee,address3, DestinationCountry, CustomFee)
center.add_shipment(shipment3)

center.printShipments()
search_code = input("Enter tracking code to search: ")
found = False

for index in range(3):
    shipment = center[index]

    if shipment is not None and shipment.trackingNumber == search_code:
        shipment.printShipment()
        found = True
        break

if not found:
    print("Shipment not found")

remove_code = input("Enter tracking code to remove: ")
removed = center.remove__Shipment(remove_code)

if removed:
    print("Shipment removed successfully")
else:
    print("Shipment not found")

center.printShipments()
