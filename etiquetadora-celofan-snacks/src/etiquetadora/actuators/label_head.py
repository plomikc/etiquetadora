class LabelHead:
    def __init__(self):
        self.position = (0, 0)  # Initial position of the label head

    def move_to(self, x, y):
        """Move the label head to the specified coordinates."""
        self.position = (x, y)
        print(f"Label head moved to position: {self.position}")

    def apply_label(self, label):
        """Apply the given label to the bag."""
        print(f"Applying label with content: '{label.content}' at position: {self.position}")