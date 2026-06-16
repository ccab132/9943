from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from models.global_data import *

from views.cz_profile import profile                # 导入cz_profile模块中的profile蓝图
from views.cz_auth import auth                      # 导入cz_auth模块中的auths蓝图
from views.cz_history import history                # 导入cz_history模块中的history蓝图
from views.cz_hero import cz_hero_bp                      # 导入cz_hero模块中的hero蓝图
from views.cz_video import video                    # 导入cz_video模块中的video蓝图
from views.cz_battle import battle                  # 导入cz_battle模块中的battle蓝图
from views.cz_literature import literature          # 导入cz_literature模块中的literature蓝图
from views.cz_memorial import memorial              # 导入cz_memorial模块中的memorial蓝图
from views.cz_chat import chat

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY
app.config['MONGODB_URI'] = 'mongodb://localhost:27017/db_cz'
app.config['PERMANENT_SESSION_LIFETIME'] = 3600  # 设置会话过期时间为1小时
app.config['UPLOAD_FOLDER'] = 'images/uploads/'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif'}

# 将可能的蓝图路由封装到元组中，以便于下面通过for循环将多个蓝图注册到主应用上
bps = (profile, auth, history, cz_hero_bp, video, battle, literature, memorial,chat)
for bp in bps:
    app.register_blueprint(bp)  # 将对应的路由实现蓝图注册到主app应用上

context = {
    "v_list": v_list,                       # 用于向图片轮播模块提供数据
}

context={
    "v_list":v_list,
    "info_list":cz_infos.split("\n"),
    "cz_loss":cz_loss,
    "cz_army":cz_army,
    "cz_leader":cz_leader,
    "cz_navs":cz_navs,
    "cz_stage":cz_stage,
}

@app.route("/")
def main():
    return render_template("/index/cz_index.html", **context)

# 实例化一个SocketIO对象
socketio = SocketIO(app, cors_allowed_origins="*")

# 聊天消息处理方法，此处只是简单的将消息广播给所有在线的客户端
@socketio.on('message')
def handle_message(message):
    print(f"{message=}")
    emit('message', message, broadcast=True)

# 客户端新建连接请求的处理方法，将用户进入聊天室的消息广播给所有在线的客户端
@socketio.on('user_info')
def handle_connect(user_info):
    emit('welcome', {'text': "欢迎 " + user_info['username'] + " 加入聊天室"}, broadcast=True)

app.secret_key = app.config['SECRET_KEY']  # 设置SECRET_KEY，用于生成令牌和验证会话
socketio.run(app,port=9943, host="127.0.0.1", debug=True,allow_unsafe_werkzeug=True)


# 导入长征英雄蓝图
from views.cz_hero import cz_hero_bp

# 注册
app.register_blueprint(cz_hero_bp)

