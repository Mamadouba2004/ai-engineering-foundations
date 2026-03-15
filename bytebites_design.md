## Final UML Design - ByteBites

classDiagram
    class Customer {
        +int id
        +String name
        +String email
        +List~Order~ purchaseHistory
        +verifyUser() Boolean
    }
    class MenuItem {
        +String name
        +Float price
        +String category
        +Float popularityRating
        +get_details() String
    }
    class Menu {
        +List~MenuItem~ items
        +filterByCategory(category: String) List~MenuItem~
    }
    class Order {
        +int customer_id
        +List~MenuItem~ selectedItems
        +Float totalCost
        +computeTotal() Float
    }
    Customer "1" --> "0..*" Order : places / tracks history
    Menu "1" *-- "0..*" MenuItem : manages collection
    Order "1" o-- "1..*" MenuItem : contains