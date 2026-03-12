from app import create_app

app = create_app()

if __name__ == '__main__':
    # 生产环境不需要 debug=True
    app.run()