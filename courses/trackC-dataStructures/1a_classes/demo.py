"""Demo for C1a: a class, two objects, and what each of them remembers."""


class Printer:
    def __init__(self, place: str, pages: int = 100) -> None:
        self.place = place
        self.pages = pages
        self.jobs = 0

    def print_pages(self, wanted: int) -> bool:
        if wanted > self.pages:
            return False
        self.pages -= wanted
        self.jobs += 1
        return True

    def __len__(self) -> int:
        return self.pages


hall = Printer("hall")
office = Printer("office", 20)

print("hall can print 30 pages:", hall.print_pages(30))
print("office can print 30 pages:", office.print_pages(30))
print(hall.place, "has", hall.pages, "pages left, and did", hall.jobs, "job")
print(office.place, "has", office.pages, "pages left, and did", office.jobs, "jobs")
print("len(hall) is", len(hall))

same = hall
same.print_pages(5)
print("after same.print_pages(5), hall has", hall.pages)
