# AIMS-mini - Use Case Diagram

```mermaid
flowchart LR
    Customer([Customer])
    Manager([Store Manager])

    subgraph AIMS["AIMS-mini System"]
        UC1([Search DVD by Title])
        UC2([Add DVD to Cart])
        UC3([Remove DVD from Cart])
        UC4([View Cart])
        UC5([Calculate Total Cost])
        UC6([Manage DVD Inventory])
        UC7([View Inventory])
    end

    Customer --- UC1
    Customer --- UC2
    Customer --- UC3
    Customer --- UC4
    UC4 -.->|include| UC5

    Manager --- UC6
    Manager --- UC7