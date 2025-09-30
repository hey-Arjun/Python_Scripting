import json

def load_data():
    try:
        with open('youtube.txt', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file)

def list_all_videos(videos):
    print("\n")
    print("*" * 130)
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['Name']} Duration: {video['Time']}")
    print("\n")
    print("*" * 130)
        

def add_video(videos):
    name = input("Enter Video name:")
    time = input("Enter Video time:")
    videos.append({'Name':name,'Time':time})
    save_data_helper(videos)


def update_video(videos):
    list_all_videos(videos)
    index = int(input("Enter video number to update:"))
    if 1 <= index <= len(videos):
        name = input("Enter video Name:")
        time = input("Enter Video time:")
        videos[index-1] = {'name':name, 'time':time}
        save_data_helper(videos)
    else:
        print("Invalid Index Selected")


def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter Video number to be deleted: "))

    if 1 <= index <= len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("Invalid Index Selected")

def main ():

    videos = load_data()
    while True:
        print("\n Youtube Manager  | choose an option")
        print("\n 1. List your fav Videos")
        print("\n 2. Add your Youtube Videos")
        print("\n 3. Update your Youtube Details")
        print("\n 4. Delete a youtube video")
        print("\n 5. Exit the App")

        choice = input("\n Enter your choice: ")
        

        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _:
                print("Invalid Choice")

if __name__  == "__main__":
    main()


