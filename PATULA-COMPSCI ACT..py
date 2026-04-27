import numpy as np

video_views = np.array([
    [1500,2000,2500,3000,3950],  # Video 1 views for each day
    [900,1000,1100,1200,1300],   # Video 2 views for each day
    [3000,3100,3200,3500,3700]   # Video 3 views for each day
])


video_names = ["Chaunzey's day in my life", "Chaunzey's mukbang", "Chaunzey's make-up haul"]


days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]


def summarize_data():
    total_views_per_video = np.sum(video_views, axis=1)
    average_views_per_video = np.mean(video_views, axis=1)
    min_views_per_video = np.min(video_views, axis=1)
    max_views_per_video = np.max(video_views, axis=1)

  
    print("\n{:<30} {:<15} {:<15} {:<10} {:<10}".format("Video", "Total Views", "Average Views", "Min Views", "Max Views"))
    print("-" * 80)

   
    for i, video in enumerate(video_names):
        print("{:<30} {:<15} {:<15} {:<10} {:<10}".format(
            video,
            total_views_per_video[i],
            average_views_per_video[i],
            min_views_per_video[i],
            max_views_per_video[i]
        ))

# Main loop
while True:
    print("\n[1] Print all data")
    print("[2] Select video")
    print("[3] Update data")
    print("[4] Summarize data")
    print("[5] Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        # Print all data
        for i, video in enumerate(video_names):
            print(f"{video}: {video_views[i]}")
    elif choice == '2':
        # Select video
        print("[0] Chaunzey's day in my life")
        print("[1] Chaunzey's mukbang")
        print("[2] Chaunzey's make-up haul")
        video_choice = int(input("Enter video choice: "))
        if 0 <= video_choice <= 2:
            print(f"{video_names[video_choice]}: {video_views[video_choice]}")
        else:
            print("GURL THAT'S NOT A CHOICE10.")
    elif choice == '3':
        # Update data
        print("[0] Chaunzey's day in my life")
        print("[1] Chaunzey's mukbang")
        print("[2] Chaunzey's make-up haul")
        video_choice = int(input("Enter video choice: "))
        if 0 <= video_choice <= 2:
            print("[0] Monday")
            print("[1] Tuesday")
            print("[2] Wednesday")
            print("[3] Thursday")
            print("[4] Friday")
            day_choice = int(input("Enter day choice: "))
            if 0 <= day_choice <= 4:
                new_views = int(input("Enter new views: "))
                video_views[video_choice, day_choice] = new_views
                print("HERE'S THE UPDATED VERSION!!!!:", video_views[video_choice])
            else:
                print("GURL THAT'S NOT A CHOICE.")
        else:
            print("GURL THAT'S NOT A CHOICE.")
    elif choice == '4':
      # Summarize data

      total_views_per_video = np.sum(video_views, axis=1)
      average_views_per_video = np.mean(video_views, axis=1)
      min_views_per_video = np.min(video_views, axis=1)
      max_views_per_video = np.max(video_views, axis=1)
  
      # Print table header
      print("\n{:<30} {:<15} {:<15} {:<10} {:<10}".format("Video", "Total Views", "Average Views", "Min Views", "Max Views"))
      print("-" * 80)
  
      # Print table rows
      for i, video in enumerate(video_names):
          print("{:<30} {:<15} {:<15} {:<10} {:<10}".format(
              video,
              total_views_per_video[i],
              average_views_per_video[i],
              min_views_per_video[i],
              max_views_per_video[i]
          ))
    elif choice == '5':
        print("Exiting...")
        break
    else:
        print("GURL THATS NOT A CHOICE.")

# 5. Reflection
# a. Why did you choose this dataset?
#I choose this data set because being a vlogger is one of my dream jobs, even though this will probably not happen to me. Tracking youtube views is a essential in the vlogging industry.

# b. How does a 2D array help organize and work with this kind of data?
# A 2D array helps organize the data by aligning video names with the views it gets daily, and it's efficient for tracking , updating and summarizing youtube views.