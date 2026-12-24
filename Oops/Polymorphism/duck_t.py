class Email:
    def send(self):
        print("Email sent!")

class SMS:
    def send(self):
        print("SMS sent!")

def notify(service):
    service.send()

notify(Email())
notify(SMS())

