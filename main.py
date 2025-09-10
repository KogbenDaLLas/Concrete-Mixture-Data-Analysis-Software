from app.model import PatentModel
from app.view import PatentView
from app.controller import PatentController

def main():
    model = PatentModel()
    view = PatentView()
    controller = PatentController(model, view)
    view.mainloop()

if __name__ == '__main__':
    main()
