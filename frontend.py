import sys
import pandas as pd

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QFormLayout,
    QGroupBox
)

from main import dtc


class MonsterClassifierUI(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("D&D Monster Tier Classifier")
        self.setMinimumWidth(400)

        self.hp = QLineEdit()
        self.cha = QLineEdit()
        self.con = QLineEdit()
        self.dex = QLineEdit()
        self.int = QLineEdit()
        self.str = QLineEdit()
        self.wis = QLineEdit()

        self.output = QLabel("")

        self.predict_button = QPushButton("Predict Tier")
        self.predict_button.clicked.connect(self.predict_tier)

        input_group = QGroupBox("Monster Statistics")
        input_layout = QFormLayout()

        input_layout.addRow("Maximum HP:", self.hp)
        input_layout.addRow("Charisma:", self.cha)
        input_layout.addRow("Constitution:", self.con)
        input_layout.addRow("Dexterity:", self.dex)
        input_layout.addRow("Intelligence:", self.int)
        input_layout.addRow("Strength:", self.str)
        input_layout.addRow("Wisdom:", self.wis)

        input_group.setLayout(input_layout)

        layout = QVBoxLayout()

        layout.addWidget(input_group)
        layout.addWidget(self.predict_button)
        layout.addWidget(QLabel("Predicted Difficulty Tier:"))
        layout.addWidget(self.output)

        self.setLayout(layout)

    def predict_tier(self):

        user_input = {
            "hp_max": float(self.hp.text()),
            "stat_block_json.ability_scores.cha": float(self.cha.text()),
            "stat_block_json.ability_scores.con": float(self.con.text()),
            "stat_block_json.ability_scores.dex": float(self.dex.text()),
            "stat_block_json.ability_scores.int": float(self.int.text()),
            "stat_block_json.ability_scores.str": float(self.str.text()),
            "stat_block_json.ability_scores.wis": float(self.wis.text())
        }

        input_df = pd.DataFrame([user_input])
        prediction = dtc.predict(input_df)
        self.output.setText(str(prediction[0]))


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MonsterClassifierUI()
    window.show()

    sys.exit(app.exec())