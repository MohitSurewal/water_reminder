import notifypy

notification = notifypy.Notify()
notification.title = "Drink water reminder"
notification.message = "Don't forget to drink water!"
notification.icon = "water.png"

notification.send()