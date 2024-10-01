import os


def change_to_project_root():
    for i in range(6):
        if '.git' in os.listdir():
            break
        os.chdir('..')