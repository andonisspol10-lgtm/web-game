class player:
    def __init__(self,modelpar,healthpar,playerimgpar,ghostimgpar,endimgpar,attackimgpar,playerpar,vl_xpar,vl_ypar,health_barpar,cooldownpar):
        self.health=healthpar
        self.model=modelpar
        self.img=playerimgpar
        self.ghost=ghostimgpar
        self.end=endimgpar
        self.attack=attackimgpar
        self.player=playerpar
        self.vl_x=vl_xpar
        self.vl_y=vl_ypar
        self.health_bar=health_barpar
        self.cooldown=cooldownpar
    def printmodel(self):
        print(self.model)
    