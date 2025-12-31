import os

def main():
    folder_path = input("処理するフォルダのパスを入力してください: ").strip()

    if not os.path.isdir(folder_path):
        print("指定されたフォルダが存在しません。")
        return

    output_path = os.path.join(folder_path, "merged.csv")

    with open(output_path, "w", encoding="shift-jis", errors="ignore") as outfile:
        for file_name in sorted(os.listdir(folder_path)):
            if file_name.lower().endswith(".csv"):
                file_path = os.path.join(folder_path, file_name)

                with open(file_path, "r", encoding="shift-jis", errors="ignore") as infile:
                    for line in infile:
                        outfile.write(line)

    print(f"縦結合CSVを作成しました: {output_path}")

if __name__ == "__main__":
    main()
