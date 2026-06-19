import os

class DocumentAgent:

    def save_file(self, uploaded_file):

        if uploaded_file is None:
            return None

        file_path = os.path.join(
            "data",
            uploaded_file.name
        )

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        return file_path