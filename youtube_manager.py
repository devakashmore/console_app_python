import json
from operator import index


def load_data():
    try:
        with open("youtube.txt", "r") as file:
            return json.load(file)


    except FileNotFoundError:
        return []


def save_data_helper(videos):
    with open("youtube.txt", "w") as file:
        json.dump(videos, file)


def list_all_videos(videos):
    print("\n")
    print("*" * 40)
    for index, video in enumerate(videos, start=1):

        print(f"{index}. {video['name']} {video['time']} ")

    print("\n")
    print("*" * 40)


def add_video(videos):
    video_name = input("Press enter video name: ")
    video_time = input("Press enter video time: ")
    videos.append({'name': video_name, 'time': video_time})
    save_data_helper(videos)


def update_video(videos):
   list_all_videos(videos)
   index =int(input("Enter the video number you want to update: "))
   if 1 <=index <= len(videos):
       name =input("Enter the new video name")
       time = input("Enter the new video time")
       videos[index-1] = {'name': name, 'time': time}
       save_data_helper(videos)
   else:
       print("invalid index selected, please select valid index")


def delete_video(videos):
    list_all_videos(videos)
    index= int(input("Enter the video number you want to delete: "))

    if 1<= index <= len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("invalid index selected, please select valid index")


def main():
    videos = load_data()

    while True:
        print("\n Youtube Manager | choose option : ")
        print("1. List All youtube videos : ")
        print("2. Add a youtube video : ")
        print("3. update a youtube video : ")
        print("4. Delete a youtube video : ")
        print("5. Exit from App : ")

        choice = input("Enter your Choice : ")
      # print(videos)

        match choice:
            case "1":
                list_all_videos(videos)
            case "2":
                add_video(videos)
            case "3":
                update_video(videos)
            case "4":
                delete_video(videos)
            case "5":
                break
            case _:
                print("invalid choice")


if __name__ == "__main__":
    main()
