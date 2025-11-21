import cv2 as cv
from PIL import Image
import os,imagehash,math,pickle,sys


dict1=read=read1=data={}

#Enter the program after creating a userid and password
def enterprogram():
    print('Are you a/an \n1. Existing User \n2. New User')
    x=int(input())
    if x==1:
        with open(r'C:\Users\ishanvi\Desktop\Ishanvi Anand Data\python\users.dat','rb') as file:
            while True:
                try:
                    read.update(pickle.load(file))
                except EOFError:
                    break

        count=0
        while count<3:
            user1=input('Enter username: ').lower()
            pass1=input('Enter password: ')
            if (user1 in read) and (read[user1]==pass1):
                print('Entered into program successfully. ')
                break

            else:
                if count==2:
                    sys.exit('Sorry, You Entered Wrong Information Thrice. Launch the Program Again. ')
                else:
                    print('Wrong Information Entered. Remaining Attempts --> ',2-count)
                    count+=1
                    continue


    if x==2:
        filex=open(r'C:\Users\ishanvi\Desktop\Ishanvi Anand Data\python\users.dat','rb')
        while True:
            try:
                read1.update(pickle.load(filex))
            except EOFError:
                break
            
        while True:
            user1=input('Enter username: ').lower()
            if user1 not in read1.keys():
                pass1=input('Enter password: ')
                if len(pass1)>=8:
                    dict1[user1]=pass1
                    with open(r'C:\Users\ishanvi\Desktop\Ishanvi Anand Data\python\users.dat','ab') as file:
                        pickle.dump(dict1,file)
                        print('Information entered. Thankyou. ') 
                    break                      
                else:
                    print('The password you entered is weak, please enter a strong password.')
            
            else:
                print('The username already exists')
                
             
enterprogram()


def takephoto():
    cam=cv.VideoCapture(0)
    result,image=cam.read()

    if result:
        cv.imshow('Image',image)
        cv.waitKey(0)
    else:
        print('No Image Detected. ')



def savephoto(directory):
    cam=cv.VideoCapture(0)
    result,image=cam.read()
    cv.imshow(' ',image)
    cv.waitKey(1)
    pathimage=directory+'newImage.jpg'

    img = cv.imread(pathimage)
    os.chdir(directory)
    filename = 'newImage.jpg'
    cv.imwrite(filename,image)
    print('Successfully saved as:',filename)

dict2={}
def photofile():
    with open(r'C:\Users\ishanvi\Desktop\Ishanvi Anand Data\python\photos.dat','rb+') as fobj:
        while True:
            n=input('Enter a name for photo : ')
            print('''Enter photo links using '\\\\' or '/' ''' )
            x=input('Enter link of photo : ')
            while True:
                try:
                    data.update(pickle.load(fobj))
                except EOFError:
                    break
            if (n in data.keys()) or (x in data.values()):
                print('The name or the link belongs to the file already')
                continue
            else:
                dict2[n]=x
            ch=input('Enter more? (y/n) ').lower()
            if ch=='n': break
            
        pickle.dump(dict2,fobj)
        print('Content successfully entered in file.')
        print('Content is -->',dict2,sep='\n')




def retrieve():
    with open(r'C:\Users\ishanvi\Desktop\Ishanvi Anand Data\python\photos.dat','rb') as file:
        while True:
            try:
                data.update(pickle.load(file))
            except EOFError:
                break
        print(data)

        while True:
            n1=input('Enter name you want to retrieve link for: ')
            if n1 in data.keys():
                print('The link of the photo',n1,'is -->',data[n1])
            else:
                print(n1,'isn\'t in the file')
            choice=input('Retrieve link for another photo? ')
            if choice.lower()=='n': 
                break


def compare():
    while True:
        print('1.Take photos now?')
        print('2. Compare already existing photos? ')
        ch1=int(input())

        if ch1==1:

            directory=input('Enter a directory to save photos: ')
            print('Taking first photo in 5 seconds. ')
            
            cam1=cv.VideoCapture(0)
            result,image1=cam1.read()
            
            cv.waitKey(5)
            gray1=cv.cvtColor(image1,cv.COLOR_BGR2GRAY)
            cv.imshow('FirstImage',gray1)

            pathimage=directory+'newImage.jpg'
            img = cv.imread(pathimage)
            os.chdir(directory)
            filename1 = 'NewImage1.jpg'
            cv.imwrite(filename1,gray1)
            print('Successfully saved as:',filename1)


            print('Taking second photo in 5 seconds. ')

            cam2=cv.VideoCapture(0)
            result,image2=cam2.read()
            gray2=cv.cvtColor(image2,cv.COLOR_BGR2GRAY)
            
            cv.waitKey(5)
            cv.imshow('SecondImage',gray2)

            pathimage=directory+'newImage.jpg'
            img = cv.imread(pathimage)
            os.chdir(directory)
            filename2 = 'NewImage2.jpg'
            cv.imwrite(filename2,image2)
            print('Successfully saved as:',filename2)


        elif ch1==2:
            filename1=input('Path of 1st photo: ')
            filename2=input('Path of 2nd photo: ')


        hash1 = imagehash.average_hash(Image.open(filename1))
        hash2 = imagehash.average_hash(Image.open(filename2))
        cutoff = 2

        difference=hash1-hash2
        diff=math.fabs(difference)
        if diff<=cutoff: print('These images are similar!')
        else: print('These images are different!')

        choice=input('Want to compare again? (yes/no) ').lower()
        if choice=='no': break



print('''MENU -->

1. Take a photo

2. Take a photo and save it in your device

3. Save various photos' links in a file (binary file)

4. Retrieve information for a photo

5. Compare two photos

6. Exit the program.''')
print()


while True:
    choice=int(input('Enter choice: '))
    if choice==1:
        takephoto()

    elif choice==2:
        dir1=input('Enter path where you want to save the image: ')
        savephoto(dir1)

    elif choice==3:
        photofile()

    elif choice==4:
        retrieve()

    elif choice==5:
        compare()

    else:
        break