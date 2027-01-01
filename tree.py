
class Node:
    def __init__(self, score):
        self.data = score
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # 1. Insert score
    def insert(self, score):
        new_node = Node(score)

        if self.root is None:
            self.root = new_node
            return

        temp = self.root

        while True:
            if score < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left

            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right

    # 2. Display scores in ascending order
    def inorder(self, temp):
        if temp:
            self.inorder(temp.left)
            print(temp.data, end=" ")
            self.inorder(temp.right)

    # 3. Find lowest score
    def lowest(self):
        if self.root is None:
            print("BST is empty")
            return

        temp = self.root

        while temp.left:
            temp = temp.left

        print("Lowest Score:", temp.data)

    # 3. Find highest score
    def highest(self):
        if self.root is None:
            print("BST is empty")
            return

        temp = self.root

        while temp.right:
            temp = temp.right

        print("Highest Score:", temp.data)

    # 4. Count students scoring above 50
    def count_above_50(self, temp):
        if temp is None:
            return 0

        count = 0

        if temp.data > 50:
            count = 1

        return (count + self.count_above_50(temp.left) + self.count_above_50(temp.right))

    # 5. Search a particular score
    # def search(self, score):
    #     temp = self.root

    #     while temp:
    #         if temp.data == score:
    #             print("Score found")
    #             return

    #         elif score < temp.data:
    #             temp = temp.left

    #         else:
    #             temp = temp.right

    #     print("Score not found")

    # 6. Find minimum node in a subtree
    # def find_min(self, temp):
    #     while temp.left:
    #         temp = temp.left

    #     return temp

    # 6. Delete a node
    # def delete(self, temp, score):
    #     if temp is None:
    #         return None

        # if score < temp.data:
        #     temp.left = self.delete(temp.left, score)

        # elif score > temp.data:
        #     temp.right = self.delete(temp.right, score)

        # else:
        #     # Case 1: No left child
        #     if temp.left is None:
        #         return temp.right

        #     # Case 2: No right child
        #     elif temp.right is None:
        #         return temp.left

        #     # Case 3: Two children
        #     min_node = self.find_min(temp.right)
        #     temp.data = min_node.data
        #     temp.right = self.delete(temp.right, min_node.data)

        # return temp

    # 7. Find average of all scores
    # def calculate_average(self, temp):
    #     if temp is None:
    #         return 0, 0

    #     left_sum, left_count = self.calculate_average(temp.left)
    #     right_sum, right_count = self.calculate_average(temp.right)

    #     total = temp.data + left_sum + right_sum
    #     count = 1 + left_count + right_count

    #     return total, count


# Main program
b = BST()

scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

for score in scores:
    b.insert(score)

print("Scores in ascending order:")
b.inorder(b.root)

print("\n")
b.lowest()
b.highest()

# print("Students scoring above 50:",
#       b.count_above_50(b.root))

# b.search(67)

# b.root = b.delete(b.root, 67)

# print("After deleting 67:")
# b.inorder(b.root)

# total, count = b.calculate_average(b.root)

# if count > 0:
#     average = total / count
#     print("\nAverage Score:", round(average, 2))
