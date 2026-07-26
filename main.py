from candidate import (
    add_candidate,
    view_candidates,
    search_candidate,
    update_candidate,
    delete_candidate,
    total_candidates,
    filter_by_status,
    sort_candidates
)

while True:
    print("\n" + "=" * 60)
    print("      CANDIDATE APPLICATION TRACKING SYSTEM")
    print("=" * 60)

    print("1. Add Candidate")
    print("2. View All Candidates")
    print("3. Search Candidate")
    print("4. Update Candidate Status")
    print("5. Delete Candidate")
    print("6. Total Candidates")
    print("7. Filter Candidates by Status")
    print("8. Sort Candidates")
    print("9. Exit")

    print("=" * 60)

    choice = input("Enter your choice: ")

    if choice == "1":
        add_candidate()

    elif choice == "2":
        view_candidates()

    elif choice == "3":
        search_candidate()

    elif choice == "4":
        update_candidate()

    elif choice == "5":
        delete_candidate()

    elif choice == "6":
        total_candidates()

    elif choice == "7":
        filter_by_status()

    elif choice == "8":
        sort_candidates()

    elif choice == "9":
        print("\nThank You for Using Candidate Application Tracking System!")
        break

    else:
        print("Invalid Choice! Please try again.")