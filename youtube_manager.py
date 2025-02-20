import json

def load_data():
    try:
        with open('data.json', 'r') as json_file:
            data = json.load(json_file)
            return data
    except FileNotFoundError:
        return []
    
def save_data(videos):
    with open('data.json', 'w') as json_file:
        json.dump(videos, json_file)
    
def list_all_videos(videos):
    print("\n")
    print("*"*20)
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['title']}")
    print("*"*20)
    print("\n")

def add_video(videos):
    name = input("Enter video name : ")
    videos.append({"title": name})
    save_data(videos)

def update_video(videos):
    list_all_videos(videos)
    index = int(input("Enter index of video to update : "))
    name = input("Enter new video name : ")
    videos[index-1]["title"] = name
    save_data(videos)

def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter index of video to delete : "))
    if 0 < index <= len(videos):
        del videos[index-1]
        save_data(videos)
    else:
        print("Invalid index")

def main():
    videos = load_data()

    while True:
        print("1. List all videos")
        print("2. Add video")
        print("3. Update videos")
        print("4. Delete video")
        print("5. Exit")
        choice = input("Enter your choice : ")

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
                print("Invalid choice")

if __name__ == "__main__":
    main()
