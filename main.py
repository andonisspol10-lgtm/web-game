import pygame
import asyncio
import copy

from players import player
from flags import allflags

mapworldnum=1

player1data=player('elf',100,pygame.image.load('untiteld4.png'),pygame.image.load('phatasma-Photoroom.png'),pygame.image.load('death.png'),pygame.image.load('untiteld4_attack.png'),pygame.Rect(30,30,60,85),0,0,pygame.Rect(10,10,200,20),0)
player2data=player('burger',150,pygame.image.load('Untitled5.png'),pygame.image.load('phatasma-Photoroom.png'),pygame.image.load('death.png'),pygame.image.load('Untitled5_attack.png'),pygame.Rect(700,30,60,85),0,0,pygame.Rect(590,10,200,20),0)

flags1=allflags(True,False,True,True,True)
flags2=allflags(True,False,True,True,True)

screen=pygame.display.set_mode((800,600))#

player1data.end=pygame.transform.scale(player1data.end,(800,600))

player1data.img=pygame.transform.scale(player1data.img,(60,85))
player1imgleft=pygame.transform.flip(player1data.img,True,False)

player1data.attack=pygame.transform.scale(player1data.attack,(60,85))#
player1data.attackleft=pygame.transform.flip(player1data.attack,True,False)#

player1data.ghost=pygame.transform.scale(player1data.ghost,(60,85))#
player2data.ghost=pygame.transform.scale(player2data.ghost,(60,85))#

countdown=30#

player2data.img=pygame.transform.scale(player2data.img,(60,85))#
player2imgleft=pygame.transform.flip(player2data.img,True,False)#

player2data.attack=pygame.transform.scale(player2data.attack,(60,85))#
player2data.attackleft=pygame.transform.flip(player2data.attack,True,False)#

clock=pygame.time.Clock()#
#region
floor=pygame.Rect(0,590,800,10)

platform1=pygame.Rect(100,450,200,10)
platform2=pygame.Rect(400,400,200,10)

wall1=pygame.Rect(0,0,5,600)
wall2=pygame.Rect(795,0,5,600)

parts1=[copy.deepcopy(floor),copy.deepcopy(platform1),copy.deepcopy(platform2)]
colar1=['brown','brown','brown']
running=True
#endregion

#region
floor=pygame.Rect(0,570,800,30)


platform1=pygame.Rect(100,560,100,10)
platform2=pygame.Rect(300,560,100,10)
platform3=pygame.Rect(500,560,100,10)
main_platform=pygame.Rect(150,400,300,10)
buildingwall1=pygame.Rect(150,250,5,150)

parts2=[copy.deepcopy(platform1),copy.deepcopy(platform2),copy.deepcopy(platform3),copy.deepcopy(main_platform),copy.deepcopy(buildingwall1),copy.deepcopy(floor)]
colar2=['brown','brown','brown','gray','gray','red']
#endregion


async def main():
    pygame.init()
    global countdown, running


    def draw_map():
        if mapworldnum==1:
            drawer=parts1
            platforms=parts1
            colar=colar1
        elif mapworldnum==2:
            drawer=parts2
            platforms=parts2
            colar=colar2
        return drawer,platforms,colar


    def world(player_vl_x,player_vl_y,grounded,platforms,wall1,wall2,player,player_num,health):
        
        for platform in platforms:
            if mapworldnum==1:
                if player.colliderect(platform):
                    if player.bottom>platform.top and player.bottom<(platform.bottom-platform.top)*5/100 + platform.top and player_vl_y>0:
                        player.bottom=platform.top
                        player_vl_y=0
                        grounded=True
                    elif player.top<platform.bottom and player.top>(platform.bottom-platform.top)*95/100 + platform.top and player_vl_y<0:
                        player.top=platform.bottom
                        player_vl_y=0
                        grounded=False
                    elif player.right>platform.left and player.right<(platform.right-platform.left)*5/100 + platform.left and player_vl_x>0:
                        player.right=platform.left
                        player_vl_x=0
                    elif player.left<platform.right and player.left>(platform.right-platform.left)*95/100 + platform.left and player_vl_x<0:
                        player.left=platform.right
                        player_vl_x=0
            if mapworldnum==2:
                if player.colliderect(platform) and platform != floor:
                    if player_vl_y>0:
                        player.bottom=platform.top
                        player_vl_y=0
                        grounded=True
                    elif player_vl_y<0:
                        player.top=platform.bottom
                        player_vl_y=0
                        grounded=False
        
            
        if player.colliderect(wall1):
            player.x=wall1.x+wall1.width
            player_vl_x=0

        if player.colliderect(wall2):
            player.x=wall2.x-player.width
            player_vl_x=0

        if player_num==1:
            if player.colliderect(player2data.player):
                if player_vl_x>0:
                    player.right=player2data.player.left
                    player_vl_x=0
                elif player_vl_x<0:
                    player.left=player2data.player.right
                    player_vl_x=0
        elif player_num==2:
            if player.colliderect(player1data.player):
                if player_vl_x>0:
                    player.right=player1data.player.left
                    player_vl_x=0
                elif player_vl_x<0:
                    player.left=player1data.player.right
                    player_vl_x=0
        if mapworldnum==2:
                if player.colliderect(floor):
                    health-=25
        

        return player_vl_x,player_vl_y,grounded,health


    def player_movement(player_vl_x,player_vl_y,grounded,key,flag,player,player_num):
        print(player)
        if player_num==1:    
            if key[pygame.K_d] and player_vl_x<5:
                player_vl_x+=1
                flag=True
            elif key[pygame.K_a] and player_vl_x>-5:
                player_vl_x-=1
                flag=False

            if key[pygame.K_SPACE] and grounded:
                player_vl_y=-20

        elif player_num==2:        
            if key[pygame.K_RIGHT] and player_vl_x<5:
                player_vl_x+=1
                flag=True
            elif key[pygame.K_LEFT] and player_vl_x>-5:
                player_vl_x-=1
                flag=False

            if key[pygame.K_UP] and grounded:
                player_vl_y=-20

        if player_vl_y<5:
                player_vl_y+=1
            
        if player_vl_x>0:
                player_vl_x-=0.5

        elif player_vl_x<0:
                player_vl_x+=0.5

        return player_vl_x,player_vl_y,grounded,flag


    def player_attack(player_health,player,flag,enemy,cooldown,click):
        if cooldown<=0 and click:
            if flag:
                attack_box=pygame.Rect(player.right,player.y,15,35)
            elif flag==False:
                attack_box=pygame.Rect(player.left-45,player.y,15,35)

            if attack_box.colliderect(enemy) and player_health>0:
                player_health-=5
                if player_health<0:
                    player_health=0
            pygame.draw.rect(screen,'yellow',attack_box)
            cooldown=15
            click=False



        return player_health,cooldown,click


    while running:
        if flags1.onetime==False or flags2.onetime==False:
            countdown-=1

        player1data.cooldown-=1
        player2data.cooldown-=1
        
        key=pygame.key.get_pressed()
        mouse=pygame.mouse.get_pressed()
        player1_health_bar=pygame.Rect(10,10,player1data.health*2,20)
        player2_health_bar=pygame.Rect(590,10,player2data.health*2,20)

        for event in pygame.event.get():

            if event.type==pygame.QUIT:
                running=False
                
        flags1.grounded=False
        flags2.grounded=False

        if player1data.health<=0:
            flags1.playerdeath=False
            flags1.onetime=False

        if player2data.health<=0:
            flags2.playerdeath=False
            flags2.onetime=False


        if flags1.playerdeath:
            player1data.player.y+=player1data.vl_y
            player1data.player.x+=player1data.vl_x
        if flags2.playerdeath:
            player2data.player.y+=player2data.vl_y
            player2data.player.x+=player2data.vl_x

        if not mouse[0] and not flags1.click and flags1.playerdeath:
            flags1.click=True
        if not mouse[2] and not flags2.click:
            flags2.click=True
        
        #region

        drawer,platforms,colar=draw_map()

        if flags1.playerdeath:
            player1data.vl_x,player1data.vl_y,flags1.grounded,player1data.health=world(player1data.vl_x,player1data.vl_y,flags1.grounded,platforms,wall1,wall2,player1data.player,1,player1data.health)
            player1data.vl_x,player1data.vl_y,flags1.grounded,flags1.flag=player_movement(player1data.vl_x,player1data.vl_y,flags1.grounded,key,flags1.flag,player1data.player,1)
        if flags2.playerdeath:
            player2data.vl_x,player2data.vl_y,flags2.grounded,player2data.health=world(player2data.vl_x,player2data.vl_y,flags2.grounded,platforms,wall1,wall2,player2data.player,2,player2data.health)

            player2data.vl_x,player2data.vl_y,flags2.grounded,flags2.flag=player_movement(player2data.vl_x,player2data.vl_y,flags2.grounded,key,flags2.flag,player2data.player,2)
        #endregion



        screen.fill('purple')
        
        pygame.draw.rect(screen,'red',player1data.health_bar)
        pygame.draw.rect(screen,'red',player2data.health_bar)

        pygame.draw.rect(screen,'green',player1_health_bar)
        pygame.draw.rect(screen,'green',player2_health_bar)

        
        #pygame.draw.rect(screen,'gray',player1) # --hitbox--
        #pygame.draw.rect(screen,'gray',player2) # --hitbox--

        if mouse[0] and flags1.click and player1data.cooldown<=0 and flags1.playerdeath:
            
            player2data.health,player1data.cooldown,flags1.click=player_attack(player2data.health,player1data.player,flags1.flag,player2data.player,player1data.cooldown,flags1.click)

            if flags1.flag==True:
                screen.blit(player1data.attack,(player1data.player.x, player1data.player.y))

            elif flags1.flag==False:
                screen.blit(player1data.attackleft, (player1data.player.x, player1data.player.y))   

        elif flags1.flag==True and flags1.playerdeath:
            screen.blit(player1data.img, (player1data.player.x, player1data.player.y))

        elif flags1.flag==False and flags1.playerdeath:
            screen.blit(player1imgleft, (player1data.player.x, player1data.player.y))

        if mouse[2] and flags2.click and player2data.cooldown<=0 and flags2.playerdeath:
            player1data.health,player2data.cooldown,flags2.click=player_attack(player1data.health,player2data.player,flags2.flag,player1data.player,player2data.cooldown,flags2.click)

            if flags2.flag==True:
                screen.blit(player2data.attack, (player2data.player.x, player2data.player.y))

            elif flags2.flag==False:
                screen.blit(player2data.attackleft, (player2data.player.x, player2data.player.y))

        elif flags2.flag==True and flags2.playerdeath:
            screen.blit(player2data.img, (player2data.player.x, player2data.player.y))

        elif flags2.flag==False and flags2.playerdeath:
            screen.blit(player2imgleft, (player2data.player.x, player2data.player.y))

        if flags1.onetime==False:
            screen.blit(player1data.ghost,(player1data.player.x,player1data.player.y))
        if flags2.onetime==False:
            screen.blit(player2data.ghost,(player2data.player.x,player2data.player.y))

        for x in range(len(drawer)):
            pygame.draw.rect(screen,colar[x],drawer[x])

        if countdown<1:
            screen.blit(player1data.end, (0,0))
        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)

    pygame.quit()
asyncio.run(main())