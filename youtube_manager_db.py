import sqlite3
from random import choice

conn = sqlite3.connect('youtube.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS videos ( id  INTEGER PRIMARY KEY AUTOINCREMENT,name  TEXT NOT NULL,time  TEXT NOT NULL)''')


def list_videos():
    cursor.execute("SELECT * FROM videos")
    for row in cursor.fetchall():
        print(row)


def add_video(name, time):
    cursor.execute("INSERT INTO videos (name, time) VALUES ( ?, ?)", (name, time))
    # cursor.commit()


def update_video(video_id, name, time):
    cursor.execute("UPDATE videos SET name = ?, time = ? WHERE id = ?", (name, time, video_id))
    # cursor.commit()


def delete_video(video_id):
    cursor.execute("DELETE FROM videos WHERE id = ?", (video_id,))
#     cursor.commit()


def main():
    while True:
        print("\n Youtube mananger app with DB")
        print("\n 1.List Video")
        print("\n 2.Add Video")
        print("\n 3.update Video")
        print("\n 4.Delete Video")
        print("\n 5.Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            list_videos()
        elif choice == '2':
            name = input("Enter the video name: ")
            time = input("Enter the video time: ")
            add_video(name, time)
        elif choice == '3':
            video_id = input("Enter video ID :")
            name = input("Enter the video name: ")
            time = input("Enter the video time: ")
            update_video(video_id, name, time)
        elif choice == '4':
            video_id = input("Enter video ID to delete:")
            delete_video(video_id)
        elif choice == '5':
            break
        else:
            print("enter valid choice")

    conn.close()


if __name__ == '__main__':
    main()
