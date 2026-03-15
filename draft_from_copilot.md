classDiagram
    class Customer {
        +String name
        +List~Order~ purchaseHistory
        +verifyUser() Boolean
    }

    class MenuItem {
        +String name
        +Float price
        +String category
        +Float popularityRating
    }

    class Menu {
        +List~MenuItem~ items
        +filterByCategory(category: String) List~MenuItem~
    }

    class Order {
        +List~MenuItem~ selectedItems
        +Float totalCost
        +computeTotal() Float
    }

    %% Relationships
    Customer "1" --> "0..*" Order : places / tracks history
    Menu "1" *-- "0..*" MenuItem : manages collection
    Order "1" o-- "1..*" MenuItem : contains