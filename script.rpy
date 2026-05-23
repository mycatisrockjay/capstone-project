
image gate:
    "images/gate.jpg"

image 77:
    "images/77.jpg"

image jiucaiyuan:
    "images/长沙临时大学韭菜园圣经学校校舍.jpg"

image teachers:
    "images/旅行团辅导团教师.jpg"

image commander:
    "images/旅行团团长黄师岳.jpg"

image lvxingtuan:
    "images/旅行团行进.jpg"

image xingcheng1:
    "images/长沙到晃县.png"

image xingcheng2:
    "images/晃县到贵阳.png"

image xingcheng3:
    "images/贵阳到盘县.png"

label start:

    scene jiucaiyuan
    show screen image_credit("图片:《长沙临时大学韭菜园圣经学校校舍》\n来源：《国立西南联合大学图史》")
    with fade
    play sound "audio/bomb.mp3" volume 2.0
    with vpunch
    "1937年7月，日本侵略者发动了全面侵华战争，卢沟桥事变后，平、津相继沦陷。"
    "昔日弦歌不辍的北京大学、清华大学和南开大学，再也难以安放一张平静的书桌。"
    "为保存中华民族教育与文化之命脉，"
    "三校被迫南迁，先在湖南长沙组建国立长沙临时大学，"
    "由三校原校长梅贻琦、蒋梦麟、张伯苓任常务委员，"
    "在战火阴影中主持校务，维系教学。"
    hide screen image_credit

    scene 77
    show screen image_credit("图片：《日军向卢沟桥地区的中国驻军发动袭击》\n来源：《图片中国百年史·上》")
    with fade
    play sound "audio/bomb.mp3" volume 2.0
    with vpunch
    "好景不长，由于长沙连遭日机轰炸，临时大学的存续再度陷入危机。"
    "1938年2月，经中华民国教育部批准，"
    "临时大学从长沙迁往昆明，并更名为国立西南联合大学（简称西南联大）。"
    hide screen image_credit

    scene gate
    show screen image_credit("图片来源：《云南抗日战争史》\n文本参考文献：\n①《蒋梦麟自传：西潮与新潮》\n②《1941年11月12日大公报香港版》\n③《马学良学述》")
    with fade
    "这场在战火中进行的大规模教育迁移，不仅是中国教育史上的一次壮举，更是世界教育史上的奇迹。"
    "1938年2月到4月，联大师生奉命以不同方式西迁。"
    "一路约800人，包括女同学，一部分体弱的男同学，不愿步行或经济宽裕者。"
    "他们以搭乘火车和轮船等海陆并用的方式出行，"
    "通过在广州、香港、越南海防等地中转，前往昆明。"
    "而另一路则主要由体格较好或经济拮据的男学生组成步行队伍——"
    "“{color=#ff0000}湘黔滇旅行团{/color}”，约300人，历时{color=#ff0000}68{/color}天，行程近{color=#ff0000}3500{/color}华里，"
    "徒步横穿湘黔滇三省，完成了一次伟大“长征”。——{color=#006666}多源史料验证整理所得{/color}"
    "这场非同寻常的教育长征，不仅磨练了师生英勇抗战、读书报国的坚定意志，"
    "更加激发了广大师生对中华民族复兴事业的强烈使命！"
    hide screen image_credit

    menu:
        "想了解更多关于湘黔滇旅行团的信息吗？"

        "参与人员":
            jump option1_personnel

        "旅行团的沿途任务":
            jump option2_tasks

        "旅行团的原计划路线":
            jump option4_originalplan

        "了解完毕":
            jump option3_done

    with dissolve
    jump chapter1

    return

# ========== 选项1：参与人员 ==========
label option1_personnel:

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    with fade
    "【学生】""通过体检的甲种赴滇就学学生，大约284人。——{color=#006666}《长沙临时大学应行发给甲种赴滇就学许可证学生名单》{/color}"
    hide screen image_credit

    scene teachers
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    with fade
    "【辅导团】""由11名同行教师组成。"
    "【辅导团】""如图从左往右起分别为李嘉言、郭海峰、李继侗、许维遹、黄钰生、闻一多、袁复礼、曾昭抡、吴征镒、毛应斗（缺王钟山）。"
    "【辅导团】""其中，黄钰生为旅行团指导委员会主席。"
    hide screen image_credit

    scene black
    with fade
    show commander at truecenter
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    "【团长】""黄师嶽中将，由湘省省主席张治中特派。"
    hide screen image_credit

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    with fade
    "【其他】""教官、事务员、医官等若干人。"

    jump back_to_menu


# ========== 选项2：沿途任务 ==========
label option2_tasks:

    scene gate
    with fade
    '【沿途任务】'"""
    ①沿途考察风土、采集标本、锻炼体魄。

    ②旅行团抵达昆明后需提交沿途调查或采集所得的旅行报告书，成绩特佳者学校将予以奖励。
    """

    jump back_to_menu

image originalplan:
    "images/湘黔滇旅行团原规划步行路线.png"
    zoom 0.75

# ========== 选项4：原计划路线 ==========
label option4_originalplan:

    scene gate
    with fade

    """
    “一、自长沙至常德一百九十三公里步行。”

    “二、自常德至芷江三百六十一公里，乘民船。”

    “三、自芷江至晃县六十五公里步行。”

    “四、自晃县至贵阳三百九十公里，乘汽车。”

    “五、自贵阳至永宁一百九十三公里步行。”

    “六、自永宁至平彝（今云南曲靖富源县）二百卅二公里乘汽车。”

    “七、自平彝至昆明二百卅七公里，步行。”——{color=#006666}1938年2月长沙临时大学关于步行赴滇路线之布告{/color}
    """

    jump back_to_menu


# ========== 选项3：了解完毕 ==========
label option3_done:

    scene gate
    with fade
    "湘黔滇旅行团是战争年代中国知识分子的生动写照。"
    "现在，让我们拨开历史的迷雾，重走这段伟大的长征路，探寻这群青年学子与教师们，"
    "在战火中如何以脚步丈量山河，以信念守护文化火种。"

    jump chapter1


# ========== 返回菜单 ==========
label back_to_menu:

    scene gate
    with dissolve

    menu:
        "还想了解其他信息吗？"

        "参与人员":
            jump option1_personnel

        "旅行团的沿途任务":
            jump option2_tasks

        "旅行团的原计划路线":
            jump option4_originalplan

        "了解完毕":
            jump option3_done





define hsy=Character("黄师嶽")
define w=Character("吴征镒")
define g=Character("郭海峰")
define l=Character("李继侗")

image hsy_stand:
    "images/hsy.png"
    zoom 0.5

image wzy:
    "images/w.png"
    zoom 0.75

image wzy1:
    "images/w1.png"
    zoom 0.25

image wzy2:
    "images/w2.png"
    zoom 0.25

image ghf:
    "images/ghf.png"
    zoom 0.75

image ghf1:
    "images/ghf1.png"
    zoom 0.25

image ljt:
    "images/ljt.png"
    zoom 0.75

image qicheng:
    "images/旅行团湘江启程ai.jpg"

image gdyy:
    "images/改道益阳.jpg"

image zzdf:
    "images/早饭过后，带好午餐干粮，整队待发.jpg"

image tjp:
    "images/脚泡.jpg"

image db:
    "images/防共碉堡ai.png"
    zoom 1.5

image taoyuan:
    "images/警报中雇船前往桃源.png"

image taohuayuan:
    "images/桃花源.jpg"

image break:
    "images/中午打尖.jpg"
    zoom 1.5

image villager:
    "images/村民.png"
    zoom 0.75

image mountain:
    "images/深山ai.jpg"

image hanfei:
    "images/深夜行李ai.jpg"

image woman:
    "images/妇女.jpg"
    zoom 1.25

image que:
    "images/分批乘车.jpg"

image car:
    "images/阻雪沅陵，乘车前往下一站.jpg"


label chapter1:
    play music "audio/无问（伴奏）-毛不易.mp3" fadein 2.0

    scene black
    
    show text "{size=72}{color=#f4e4bc}湖南：启程{/color}{/size}" at truecenter with dissolve
    
    pause
    
    hide text with dissolve

    scene jiucaiyuan
    show screen image_credit("图片:《长沙临时大学韭菜园圣经学校校舍》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年2月19日")
    "1938年2月19日，下午，旅行团全体成员在长沙圣经学校集合。"
    show hsy_stand
    hsy '''
    此次步行迁滇，旅行团采用军事管理。

    因此全体团员应统一着装，着土黄色军服，并绑腿。

    另外，干粮袋、水壶、棉大衣和油纸雨伞均已分发给各位，以供步行途中使用。
    '''
    hide hsy_stand with dissolve
    "结束讲话后，旅行团登上停靠在江边的民船，静候出发。"
    hide screen image_credit

    scene qicheng
    show screen image_credit("图片来源：豆包生成\n文本参考文献：\n①《闻一多书信选集》\n②《参加湘黔滇旅行团的点滴体会》")
    show screen date_label("1938年2月20日")
    "1938年2月20日，夜色渐深，"
    "五条民船在满天星斗下静静地驶离了长沙。"
    "旅行团原定于19日启程，预定的船在当天没有到齐，"
    "因而拖到20日晚才发船。——{color=#006666}多源史料验证整理所得{/color}"
    hide screen date_label

    scene black
    show gdyy at truecenter with dissolve
    show screen image_credit("图片：《湘黔滇旅行团改道益阳》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年2月22日")
    "2月22日，中午抵达甘溪港。"
    "旅行团原本计划出甘溪港由沅水去常德，"
    "因自甘溪港上行中间有一段水太浅不能行船，"
    "于是旅行团临时改变路线，转东南驶向益阳，打算从益阳起开始步行。"
    hide screen date_label

    scene zzdf
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年2月23日")
    "2月23日，吃过早餐后，旅行团沿着资水进发益阳，一小时便临城下。"
    "过益阳二十余里的林间小径，丘陵起伏，松杉遮日。"

    scene lvxingtuan
    show wzy1 at Position(xpos=0.17, ypos=1.0) with dissolve
    w "（眼睛一亮）海峰，你看那人，是不是李师？"
    hide wzy1 with dissolve

    show ghf at Position(xpos=0.8, ypos=1.0) with dissolve
    g "（顺着方向望去）可不是嘛！真是李继侗先生，没想到在这儿遇上了。"
    hide ghf with dissolve

    show ghf1 at Position(xpos=0.8, ypos=1.0) with dissolve
    g "（提高音量）李继侗先生！"
    hide ghf1 with dissolve

    show ljt at center with dissolve
    l"（带领着一队学生步行，听见声音转过身）征镒、海峰，我估摸着你们前几日押运行李，行程会慢些。没想到在这汇合上了。"
    hide ljt with dissolve

    show wzy2 at Position(xpos=0.17, ypos=1.0) with dissolve
    w"（快步上前，拱手示意）我们二人押着行李汽车，今天才启程，一路紧赶，刚过益阳没多久。"
    hide wzy2 with dissolve

    show ghf at Position(xpos=0.8, ypos=1.0) with dissolve
    g"是啊李师，这一路尽是丘陵，松杉成林，还有不少油茶，倒真是湘中独有的景致。"
    hide ghf with dissolve

    show ljt at center with dissolve
    l"""
    可不是嘛。
    
    既然遇上了，你们便随我这队伍一同步行，好好看看这沿途景致。
    """
    hide ljt with dissolve

    "吴征镒和郭海峰因押运行李比大队晚几天出发，23日才启程至益阳后加入步行。"
    "夜晚，旅行团宿军山铺。"
    "第一天步行便走了四十里。"
    hide screen date_label

    show screen date_label("1938年2月24日")
    "2月24日，今日全程共行五十里，下午三时抵达并夜宿太子庙。"
    hide screen image_credit
    hide screen date_label

    scene tjp
    show screen image_credit("图片：《湘黔滇旅行团日常——挑脚泡》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年2月25日")
    "2月25日，旅行团在早晨于阴沉的天色下离开太子庙。"
    "中午过牛路滩，又二十里至薛家铺，休息一小时，下午二时许至石门桥并夜宿于此。"
    "这天为全程中最感疲乏与脚痛的一天，很多同学脚上都磨起了泡。"
    menu:
        "想了解更多关于脚泡的内容吗？"

        "了解更多":
            jump tjp_explain

        "不需要，继续剧情":
            jump tjp_continue

# ========== 挑脚泡知识补充 ==========
label tjp_explain:

    "徒步行军的前几天，挑脚泡是旅行团每天晚上的固定节目。"
    "因脚泡无法行走的队员，可凭两位大队长的签条临时搭乘运送行李的卡车。"
    "日子久了，脚底磨厚了，脚泡也就不见了。"
    
    jump tjp_continue





label tjp_continue:

    scene db
    show screen image_credit("图片来源：Gemini生成\n参考文献：\n①《击破“乌龟壳”——评析解放战争时期我军打碉堡战术》\n②《19世纪末至20世纪前半期中国的军事工程》")
    show screen date_label("1938年2月26日")
    "2月26日，旅行团行三十里渡沅水至常德县城，见到“防共”碉堡，宿县立中学。"
    menu:
        "想多了解一些碉堡的内容吗？"

        "什么是碉堡":
            jump db_explain

        "碉堡周围所需的基本防御设施":
            jump db_defense

        "了解完毕":
            jump db_continue
    hide screen date_label

    show screen date_label("1938年2月27日")
    "2月27日，仍宿常德，市上见槟榔摊甚多（五溪蛮习俗的遗留）。"
    hide screen image_credit
    hide screen date_label


label taoyuan_continue:
    
    scene taoyuan
    show screen image_credit("图片来源：Gemini生成")
    show screen date_label("1938年2月28日")
    "2月28日，旅行团有许多同学因昨日第二次注射伤寒预防针起反应，不便步行，因此旅行团改变计划。"
    play sound "audio/防空警报.mp3" volume 0.75
    "早晨九时雇船前往桃源，在空袭警报中驶离常德。"
    "下午一时抵童黄州，因水浅不能上驶，于是弃舟登陆。"
    scene zzdf
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    "旅行团抄过山坡下的田塍，渡过溪上的小桥，"
    "经过一小时到达桃源，并借了几间农家外屋作为今夜的栖息之所。"
    hide screen image_credit
    hide screen date_label

    scene black
    show taohuayuan at truecenter
    show screen image_credit("图片：《旅行团游览桃花源》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月1日")
    "3月1日，早上8时出发，步行大约三十到四十里至桃花源。"
    "“桃花源有桃花观，观内有古桃花潭，潭水甚浅，潭后为秦人古洞，洞深丈余，前后发亮。”——{color=#006666}《“长征日记”——由长沙到昆明》{/color}"
    hide screen image_credit
    scene break
    show screen image_credit("图片：《湘黔滇旅行团日常》\n来源：《国立西南联合大学图史》")
    "又三十里到郑家驿宿，一路上有茶滩可以休息。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月2日")
    "3月2日，雨中行。"
    "沅水渐急，梯田渐多，一路上常可以看到利用水利灌溉磨木浆造纸的。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月3日")
    "3月3日，雨不止。"
    "临走前，好心的村民叮嘱道"
    show villager at center with dissolve
    '村民'"老师们，同学们，前面多绿林朋友你们要当心些啊！"
    hide villager with dissolve
    "沅陵芷江一带的湘西股匪非常嚣张，旅行团接下来的路需要加倍小心。"
    "过太平铺入沅陵境，杉林茶山渐盛，男女老幼皆以布包头。"
    hide screen image_credit
    hide screen date_label

    scene mountain
    show screen image_credit("图片来源：GPT Image 2 Pro生成")
    show screen date_label("1938年3月4日")
    "3月4日，旅行团渐入深山。"
    "沿途山道旁能看到煤、银、铁诸矿，杉林一路蔓延。"
    "村女装束古旧，但甚美观，时而有看到长大脖子的。"
    "晚宿黄公坪一小村，本日行八十里，大家都非常疲劳。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月5日")
    "3月5日，昨晚听说有匪万余渡河来犯，许多同学不敢入睡。"
    "今天由李继侗负责押送行李车。"
    play sound "audio/枪声.mp3" volume 2.0
    "旅行团过文昌坪时人家多闭户，从小路上坡后还听见了一声枪响。"
    hide screen image_credit
    scene hanfei
    show screen image_credit("图片来源：Gemini生成")
    "夜宿凉水井山边小村，行李车终于在夜幕中抵达。"
    show wzy at Position(xpos=0.5, ypos=1.0) with dissolve
    "吴征镒等人得知行李车抵达后，前来协助搬运行李。"
    menu:
        "夜色如墨，四周寂静无声。如果你是吴征镒，此时你会选择："

        "使用手电筒照明并搬运行李":
            jump choice_wrong_light

        "摸黑搬运行李":
            jump choice_right_dark


# ========== 选项1：什么是碉堡 ==========
label db_explain:

    "碉堡，俗称“炮楼”。"
    "多用砖、石、混凝土等为主要建筑材料，通常为两层以上的高大工事，多用于射击和瞭望。"
    "有圆形、方形、多角形等数种形状。"
    "这种碉堡在抗日战争时期最为常见，侵华日军大量构筑这种工事，用以封锁、分割我军抗日根据地。"

    jump db_back


# ========== 选项2：碉堡周围的防御设施 ==========
label db_defense:

    "①在距碉堡 10~15 米处构筑外壕，壕宽 2.5~5 米，深 2 米以上，壕壁陡峭，壕底插入竹签并蓄水形成障碍"
    "②在壕沟靠碉堡一侧的岸上，用土和石头砌一堵与人等高的墙，墙体开几个孔用于枪炮射击。"
    "③在距碉堡 50 米处布设铁丝网。"
    "④布设鹿砦、竹木钉和铁蒺藜等障碍物。"
    "⑤在碉堡上覆盖伪装设施等。"

    jump db_back


# ========== 返回菜单 ==========
label db_back:

    menu:
        "还想了解其他碉堡相关内容吗？"

        "什么是碉堡":
            jump db_explain

        "碉堡周围所需的基本防御设施":
            jump db_defense

        "了解完毕":
            jump db_continue


# ========== 选项3：了解完毕，继续主线 ==========
label db_continue:

    show screen date_label("1938年2月27日")
    "2月27日，仍宿常德，市上见槟榔摊甚多（五溪蛮习俗的遗留）。"

    hide screen date_label
    hide screen image_credit

    jump taoyuan_continue

    # 后续剧情继续...

# ========== 错误选项：使用手电筒 ==========
label choice_wrong_light:

    # 屏幕震动 + 远处枪声，营造危险感

    "手电筒的光柱在黑夜中格外刺眼。"
    with vpunch
    play sound "audio/枪声.mp3" volume 2.0

    "远处山岗上，几点火星一闪而过——"

    "{color=#cc3333}{size=38}那是土匪的枪口，你惊动了他们。{/size}{/color}"

    "夜间光源极易暴露目标，土匪往往潜伏在暗处，"
    "任何亮光都会成为活靶子，给队伍带来危险。"

    "因此，应该禁用手电筒。"

    menu:
        "是否重新考虑？"

        "重新选择":
            "你迅速熄灭光源，手心沁出一层冷汗……"
            jump hanfei_choice_menu

        "继续剧情":
            jump hanfei_continue


# ========== 正确选项：摸黑搬运 ==========
label choice_right_dark:

    "你和其他人一道在黑暗中摸索着，在细田埂里来回走了三里多地搬运行李。"
    
    "没有光，就没有目标。"

    "在当时的湘西地区，土匪活动频繁。"
    
    "摸黑行动虽然辛苦，却是保全队伍安全的好办法。"

    jump hanfei_continue


# ========== 公共选择入口（用于返回重选）==========
label hanfei_choice_menu:

    menu:
        "夜色如墨，四周寂静无声。如果你是吴征镒，此时你会选择："

        "摸黑搬运行李":
            jump choice_right_dark





image 314:
    "images/风林寺.jpg"
    zoom 1.5

image 315:
    "images/315.png"

image 316:
    "images/侗人.png"
    zoom 1.5

# ========== 继续主线 ==========
label hanfei_continue:

    hide wzy with dissolve

    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月6日")
    "3月6日，旅行团于连宵风雨中出发，二十里至沅陵，宿辰阳驿，见马伏波祠。"
    hide screen image_credit
    hide screen date_label

    scene black
    show woman at truecenter
    show screen image_credit("图片：《湘黔滇旅行团旅途所见——背孩子的农家妇女》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月7日")
    "3月7日，暴风雨过后，大雪又光临沅陵。"
    "于是旅行团渡沅江游沅陵。"
    "“沅陵桔柚甚多，妇女任劳苦，善以竹器负物，急行山路，男子不及。”——{color=#006666}《“长征日记”——由长沙到昆明》{/color}"
    hide screen image_credit
    hide screen date_label

    scene que
    show screen image_credit("图片：《旅行团自沅陵分批乘车》\n来源：《中国教育史上的一次创举》")
    show screen date_label("1938年3月8日-1938年3月11日")
    "8日至11日阻雪沅陵。"
    show screen date_label("1938年3月12日")
    "3月12日，因近日雨雪不断，湘西又常有土匪出没，"
    "旅行团决定分批乘坐公路局汽车出发至晃县。"
    scene car
    show screen image_credit("图片：《湘黔滇旅行团乘车前往晃县》\n来源：《国立西南联合大学图史》")
    "出发时，路上还有积雪没化。"
    "山一层叠着一层，路也很陡很不好走。"
    "车子加大马力往上爬的时候，时不时还会往后打滑，十分危险。"
    "吴征镒所乘汽车中途抛锚进行修理，修好后半途又遇故障，夜晚才抵达芷江。"
    "而旅行团部分队伍已于这天晚上抵达晃县。"
    show screen date_label("1938年3月13日")
    "3月13日，吴征镒所乘汽车再次出问题，候车至11时启行。"
    "最终于下午抵晃县，与部分队伍汇合。"
    scene xingcheng1
    show screen image_credit("图片：《湘黔滇旅行团行军路线图（杨启元绘）》\n来源：《国立西南联合大学图史》")
    "截至目前，从长沙至晃县，旅行团已完成635.5公里的旅程。"
    "距目的地昆明还有1028.1公里。"
    hide screen image_credit
    hide screen date_label

    scene 314
    show screen image_credit("图片来源：Gemini生成")
    show screen date_label("1938年3月14日")
    "3月14日，团长的车在辰谿抛锚了，一些团员便趁着这会去逛了老城区。"
    "晚上，游览风林寺时发现里面有个小学校，其实是以前的私塾，学生还在读《四书》和《五经》。"
    hide screen image_credit
    hide screen date_label

    scene 315
    show screen image_credit("图片来源：Gemini生成")
    show screen date_label("1938年3月15日")
    "3月15日，这天赶集，见到了很多侗族人。"
    "晚上，在沙滩上举办营火会，闻一多给大家讲了一些古老的神话传说。"
    hide screen image_credit
    hide screen date_label

    scene 316
    show screen image_credit("图片来源：Gemini生成")
    show screen date_label("1938年3月16日")
    "3月16日，袁希渊等人去参观汞矿，用土办法炼朱砂。"
    "一些团员则进山至神岗溪探访侗家村落。"
    hide screen image_credit
    hide screen date_label

    with dissolve
    jump chapter2
    stop music fadeout 2.0

    return






define mfmn=Character("苗妇苗女")

image gz1:
    "images/Guizhou/鲇鱼堡.jpg"

image gz2:
    "images/Guizhou/玉屏县政府布告.jpg"

image gz3:
    "images/Guizhou/玉屏县童子军和县长等列队欢迎旅行团.jpg"

image xiaodi:
    "images/Guizhou/玉屏箫笛.png"
    zoom 0.75

label chapter2:
    play music "audio/无问（伴奏）-毛不易.mp3" fadein 2.0

    scene black
    
    show text "{size=72}{color=#f4e4bc}贵州：经过{/color}{/size}" at truecenter with dissolve
    
    pause
    
    hide text with dissolve

    scene gz1
    show screen image_credit("图片：《鲇鱼堡》\n来源：《中国教育史上的一次创举》")
    show screen date_label("1938年3月17日")
    "3月17日，微雨中经过酒店塘，由保安队护送出境，行三十里至鲇鱼铺，此为湘黔交界处。"
    "距长沙六百三十五点五公里，距贵阳三百七十二公里。"
    "又三十八里抵玉屏，县内热情欢迎旅行团。"
    scene black
    show gz2 at truecenter
    show screen image_credit("图片：《玉屏县政府布告》\n来源：《国立西南联合大学图史》")
    "贵州省玉屏县政府为欢迎旅行团发出的布告："
    "“查临时大学近由长沙迁昆明，各大学生徒步前往。”"
    "“今日（十六）可抵本县住宿。”"
    "“本县无宽大旅店，兹指定城厢内外商民住宅，概为各大学生住宿之所。”"
    "“凡县内商民，际此国难严重，对此复兴民族领导者——各大学生，”"
    "“务须爱护备至，将房屋腾让，打扫清洁，欢迎入内暂住，并予以种种之便利。”——{color=#006666}《行年二十步行三千》{/color}"
    "读到这里，大家深感肩上使命之神圣。"
    "旅行团能够顺利完成徒步迁徙与沿途各级政府和民众的爱护与支持密不可分。"
    scene gz3
    show screen image_credit("图片：《玉屏县童子军和县长等列队欢迎旅行团》\n来源：《中国教育史上的一次创举》")
    "全体宿县衙门内，并开联欢大会，曾昭抡向小学生演讲。"
    "玉屏产石竹，以制玉屏箫及竹杖，是闻名世界的竹制品产地。"
    show xiaodi at truecenter
    show screen image_credit("图片来源：GPT Image 2 Pro生成\n参考：《玉屏箫笛博物馆》")
    "县城中的商店也多是经营竹制品的，因此团内几乎每人购一根。"
    hide xiaodi with dissolve
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月18日")
    "3月18日，行五十里至青溪，青溪是黔省最小的县。"
    show screen date_label("1938年3月19日")
    "3月19日，由小道行九十里至镇远。道路泥泞，行走维艰。"
    "有数位同学生病，乘坐滑竿随行。"
    hide screen image_credit
    hide screen date_label
    menu:
        "是否想要了解“滑竿”？"

        "什么是“滑竿”":
            jump huagan_explain

        "不需要，继续剧情":
            jump lvxingtuan_continue

image huagan:
    "images/Guizhou/滑竿ai.png"

# ========== 滑竿知识补充 ==========
label huagan_explain:
    scene black
    show huagan at truecenter
    show screen image_credit("图片来源：Gemini生成\n参考文献：《滑竿、轿子、踩桥》")
    "在旧时交通欠发达时期，滑竿是一种轻便的交通工具。"
    "其构造简精，其规格一般长约三米以内，宽约六十厘米，外形类似于现代的担架。"
    "主要以竹竿和竹篾编织为主，配有软垫及遮阳避雨的篷布。"
    "因此，滑竿不仅具备遮雨防晒、安稳舒适的实用功能，还兼具观光视野开阔的特点。"
    hide huagan with dissolve
    jump lvxingtuan_continue


image gz4:
    "images/Guizhou/木板ai.jpg"

image fig1:
    "images/Guizhou/苗妇苗女ai.png"
    zoom 0.75

image gz5:
    "images/Guizhou/镇雄关之一.jpg"
    zoom 1.75

image gz6:
    "images/Guizhou/鹅翅膀.jpg"

image gz7:
    "images/Guizhou/重安铁索桥.jpg"
    zoom 2.0

image gz8:
    "images/Guizhou/盛装的仡兜族少女.jpg"
    zoom 2.0

image gz9:
    "images/Guizhou/华尔兹.jpg"
    zoom 2.0

image gz10:
    "images/Guizhou/牟珠洞.jpg"

image gz11:
    "images/Guizhou/贵阳.jpg"

image yangming:
    "images/Guizhou/阳明洞.jpg"

image gz12:
    "images/Guizhou/贵州平坝集市.jpg"
    zoom 0.75

image gz13:
    "images/Guizhou/吴三桂的腰刀及朝笏.jpg"
    zoom 0.75

image gz14:
    "images/Guizhou/黄果树瀑布.jpg"
    zoom 0.75

image gz15:
    "images/Guizhou/渡盘江.jpg"

image gz16:
    "images/Guizhou/渡盘江1.jpg"

image gz17:
    "images/Guizhou/庆祝台儿庄大捷.jpg"

image gz18:
    "images/Guizhou/黄钰生与旅行团中全体南开大学团员于贵州盘县合影.jpg"

image gz19:
    "images/Guizhou/快到亦资孔旅行团躺在草地上休息.jpg"

label lvxingtuan_continue:
    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月20日")
    "3月20日，折经公路登盘山，天已晴朗，升十二公里至拔海九百五十公尺。"
    "盘山为黔东险要，公路盘折甚险。"
    "又行二十里，宿府城县立第一女小。"
    hide screen image_credit
    hide screen date_label

    scene gz4
    show screen image_credit("图片来源：豆包生成")
    show screen date_label("1938年3月21日")
    "3月21日，一些学生探访湧溪大土寨青苗，由专员公署副官和区公所主任的引导参观。"
    "寨门前挂着一块木板上写着："
    "现当时局不靖，本寨公议于寨周围裁有竹签，幷放有弩箭，"
    "凡我乡人，以及外处人等，请勿黑夜入寨，免遭误伤，"
    "倘有强横不信或被签伤或被弩死，不与本寨相干，恐人不知，特此县牌通告。"
    "入寨后，两户苗家为学生们煑了饭和青菜，大家便在高不过一尺的方桌上吃了一顿苗饭。"
    "饭后，学生们坐在草地唱起歌来。"
    show fig1 with dissolve
    "苗妇苗女们闻声都出来了，接着她们也唱了，歌声清脆，尾音幽长充满着忧郁。"
    mfmn "【歌词译意】你们离别了家乡，老母亲思念你们；室中暖，野外凉；可是你们做了官，老母亲在家也欣欢。"
    hide mfmn with dissolve
    hide screen image_credit
    hide screen date_label
    
    scene black
    show gz5 at truecenter
    show screen image_credit("图片：《镇雄关》\n来源：《中国教育史上的一次创举》")
    show screen date_label("1938年3月22日")
    "3月22日，由镇远至施秉八十里。"
    "途中经过文德关和镇雄关，其形势甚为险扼，"
    scene gz6
    show screen image_credit("图片：《鹅翅膀工程》\n来源：《中国教育史上的一次创举》")
    "鹅翅膀工程亦甚奇特。"
    "午后由岔路游览诸葛洞，颇为幽邃奇丽。"
    "正巧遇上赶集，可以看到很多青苗。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月23日")
    "3月23日，沿路景色单调，童山甚多。"
    "常有哨兵，遇马帮数次，都是往来于贵阳、镇远之间的。"
    "行三十里至飞云岩。"
    hide screen image_credit
    hide screen date_label

    scene black
    show gz7 at truecenter
    show screen image_credit("图片：《重安铁索桥》\n来源：《中国教育史上的一次创举》")
    show screen date_label("1938年3月24日")
    "3月24日，三十里至重安，经观音山拔海一千五百公尺，为湘黔线最高点。"
    "重安为大镇，跨江上有铁索桥。其县境内有苗人七种，占人口百分之七十五。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月25日")
    "3月25日，访苗寨，苗民生活极简朴，均自耕自织。"
    hide screen image_credit
    hide screen date_label

    scene black
    show gz8 at truecenter
    show screen image_credit("图片：《盛装的仡兜族少女》\n来源：《中国教育史上的一次创举》")
    show screen date_label("1938年3月26日")
    "3月26日，举行汉苗联欢会，仡兜族长携仡兜族几个少年少女表演节目。"
    "苗民吹芦笙跳舞，同学唱歌。"
    scene black
    show gz9 at truecenter
    show screen image_credit("图片：《李继侗和徐医官跳华尔兹》\n来源：《中国教育史上的一次创举》")
    "李继侗和徐医官起了舞兴，跳了一曲华尔兹。"
    "曾昭抡同苗民喝酒，被灌大醉，黄团长也舞了手杖。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月27日")
    "3月27日，天高气畅，旅行团经过井子哨，然后经枲阳桥渡河至羊老（杨老村），"
    "又十五里为甘巴哨新街，再十五里抵宿马场坪。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月28日")
    "3月28日，昨夜大雨，路极泥泞。过黄丝上江西坡，行七十里入贵定。"
    hide screen image_credit
    hide screen date_label

    scene black
    show gz10 at truecenter
    show screen image_credit("图片：《牟珠洞》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月29日")
    "3月29日，行二十里至牟珠洞。"
    "“洞口石笋一株，高二丈，径二尺余，距底三分之一高处有裂痕。”——{color=#006666}《“长征日记”——由长沙到昆明》{/color}"
    "本日行五十里达龙里，县城十分萧条，这里的人多食包谷。"
    hide screen image_credit
    hide screen date_label

    scene gz11
    show screen image_credit("图片：《贵阳》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月30日")
    "3月30日，旅行团入贵阳县境。整队在阴雨中入城，草鞋粘上了不少泥巴，看起来十分狼狈。"
    scene xingcheng2
    show screen image_credit("图片：《湘黔滇旅行团行军路线图（杨启元绘）》\n来源：《国立西南联合大学图史》")
    "截至目前，从晃县至贵阳，旅行团已完成656.1公里的旅程。"
    "行程已经过半。"
    "距目的地昆明还有1028.1公里。"
    hide screen image_credit
    hide screen date_label

    scene gz11
    show screen image_credit("图片：《贵阳》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年3月31日-1938年4月3日")
    "自30日入境贵阳后，旅行团一直在贵阳境内。"
    "这几天里，教师辅导团赴清华老校长周诒春所设晚宴；"
    scene black
    show yangming at truecenter
    show screen image_credit("图片：《贵阳阳明洞》\n来源：《国立西南联合大学图史》")
    "部分人游黔灵山及麒麟洞，部分人游东山阳明先生祠。"
    hide screen image_credit
    hide screen date_label

    scene gz11
    show screen image_credit("图片：《贵阳》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月4日")
    "4月4日，旅行团于雨中离开贵阳。"
    hide screen image_credit
    hide screen date_label

    scene black
    show gz12 at truecenter
    show screen image_credit("图片：《贵州平坝集市》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月5日")
    "4月5日，到达平坝。见苗人甚多，包着不同的头帕。"
    hide screen image_credit
    hide screen date_label

    scene black
    show gz13 at truecenter
    show screen image_credit("图片：《吴三桂的腰刀及朝笏》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月6日")
    "4月6日，离开平坝向西南行三十余里，右侧有天台山，山形如印。"
    "峭壁间有五龙寺，寺内有吴三桂腰刀及朝笏各一。"
    "继续前行到达安顺，安顺为黔西重镇，因此市面繁荣整洁。"
    "安顺的苗人有七八种，占全县人口二十余万的四分之一，文化亦较发达。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月7日")
    "4月7日，游南郊华严洞。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月8日")
    "4月8日，行六十二里平路抵达镇宁，吴征镒等十余人参观火牛洞，回城后大肆宣传。"
    show wzy at center with dissolve
    w "火牛洞的钟乳上下直贯，纤细洁白，若水帘之垂，若雪松之蟠，亦若璎珞，亦若冕旒。"
    hide wzy with dissolve
    "结果全团都去参观了，甚至有去两三遍或第二天早晨临走之前又去玩的。"
    hide screen image_credit
    hide screen date_label

    scene black
    show gz14 at truecenter
    show screen image_credit("图片：《黄果树瀑布》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月9日")
    "4月9日，出镇宁，过安庄坡，时见罂粟田于谷地。"
    "到白水街看白水河大瀑布，再往下约六里到黄果树大瀑布，浩浩汤汤，气势恢宏。"
    "继续前行，下坡又复上坡，便到了大坡顶，可望见对面的关索岭。"
    "下行至灞陵桥，再上坡至关岭场，夜宿大觉寺。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月10日")
    "4月10日，全日行五十里，不见人烟，夜宿永宁。"
    hide screen image_credit
    hide screen date_label

    scene black
    show gz15 at truecenter
    show screen image_credit("图片：《旅行团渡盘江》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月11日")
    "4月11日，阴而不雨，路滑难行。荒坡草高如人。"
    "陆续下行，十二时至盘江，因铁索桥3月间断坏，旅行团只能分批划小船渡江。"
    "小船狭窄仅容五六人，头尖尾截。桨长柄铲形，两人前后划之。"
    "乘客都顺蹲坐舟中，两手紧紧扶舷，不得起立乱动。"
    scene gz16
    show screen image_credit("图片：《旅行团渡盘江》\n来源：《中国教育史上的一次创举》")
    "舟先慢行沿岸上溯，近桥时突然一转，船顺流而下势如飞鸟。"
    "将到岸时，又拨转上溯。"
    "船在中流时，最险亦最有趣，胆小者多不敢抬头。"
    "上岸后，二十五里至哈马庄。"
    "旅行团本打算宿营于此，但山顶小村，水菜无着，临时决定宿安南（今黔西南布依族苗族自治州晴隆县）。"
    "又走十八里到了小城街上，晚间因铺盖、炊具多耽搁在盘江东岸，"
    "一大群同学像逃荒者一般，饥寒疲惫，在县政府大堂上挨坐了一夜。"
    "辅导团的曾昭抡、李嘉言和闻一多也陪坐了一夜。"
    hide screen image_credit
    hide screen date_label

    scene gz17
    show screen image_credit("图片：《庆祝台儿庄大捷》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月12日-1938年4月13日")
    "12日-13日，休息。在此期间举行庆祝台儿庄胜利游行大会。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月14日")
    "4月14日，到达普安县，全日行约三十五公里。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月15日")
    "4月15日，休息。"
    hide screen image_credit
    hide screen date_label

    scene gz18
    show screen image_credit("图片：《黄钰生与旅行团中全体南开大学团员于贵州盘县合影》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月16日")
    "4月16日，抵达盘县（今贵州省六盘水市盘州市），县内小学生齐来迎接旅行团。"
    scene xingcheng3
    show screen image_credit("图片：《湘黔滇旅行团行军路线图（杨启元绘）》\n来源：《国立西南联合大学图史》")
    "截至目前，从贵阳至盘县，旅行团已完成412.3公里的旅程。"
    "距目的地昆明还有243.8公里。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月17日")
    "4月17日，旅行团游碧云山下水洞。"
    "洞口很大，下有小河，岩石峥嵘，有石龙，石棺，石田，石池等。"
    hide screen image_credit
    hide screen date_label

    scene gz19
    show screen image_credit("图片：《快到亦资孔旅行团躺在草地上休息》\n来源：《中国教育史上的一次创举》")
    show screen date_label("1938年4月18日")
    "4月18日，日光明丽，春风和畅。"
    "旅行团行九十六里，抵达亦资孔（盘县西区的一个大镇）。"
    hide screen image_credit
    hide screen date_label

    with dissolve
    jump chapter3

    return
    


image yn1:
    "images/Yunnan/旅行团经过黔滇交界的胜境关.jpg"
    zoom 0.75

label chapter3:
    play music "audio/无问（伴奏）-毛不易.mp3" fadein 2.0

    scene black
    
    show text "{size=72}{color=#f4e4bc}云南：终点{/color}{/size}" at truecenter with dissolve
    
    pause
    
    hide text with dissolve

    scene black
    show yn1 at truecenter
    show screen image_credit("图片：《旅行团经过黔滇交界的胜境关》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月19日")
    "4月19日，天气晴。"
    "从亦资孔西行至胜境关，此处南可遥望沾益、曲靖，为入滇的第一门户。"
    "“我们到了云南了！云南是富庶的地方啊！”旅行团的成员们欢呼着，"
    "入境云南，便代表着离胜利不远了。"
    "旅行团继续前行，又十五里抵达平彝（今云南省曲靖市富源县）。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月20日")
    "4月20日，入平彝城内，见平彝很多人患大脖子病（学名瘿袋，俗称喉瘤），尤其是妇女。"
    menu:
        "是否想要了解平彝很多人患大脖子病的原因？"

        "了解原因":
            jump dabozi_explain

        "不需要，继续剧情":
            jump chapter3_continue

# ========== 大脖子病知识补充 ==========
label dabozi_explain:

    "平彝大脖子病高发主要有两方面原因。"
    "一是自然环境因素，当地的盐和水中缺碘；"
    "二是社会经济因素，劳工与贫困人群日常饮食营养条件差，因此大脖子病也多发于这类人群。"
    "缺碘会导致甲状腺发炎，脖子变大。"
    "而妇女患者占比较高的现象，则与产后营养分配有关。"
    "妇女产后将营养分给小孩，而自身碘摄入不足，"
    "导致甲状腺代偿性增生，所以妇女患病较多多。"
    jump chapter3_continue
    
image yn2:
    "images/Yunnan/地保敲锣.jpg"

image yn3:
    "images/Yunnan/旅行团到达大板桥镇.jpg"

image wnl:
    "images/Yunnan/小憩片刻的闻一多（左）与李继侗（右）.jpg"
    zoom 1.75

label chapter3_continue:

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月21日")
    "4月21日，全日多行石灰岩小山间。路途平坦宽阔，果松林不断。六十五里至白水。"
    hide screen image_credit
    hide screen date_label

    scene black
    show yn2 at truecenter
    show screen image_credit("图片：《地保敲锣》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月22日")
    "4月22日，晴而多风，入滇以后均如此。"
    "行四十五里至沾益，并于此用餐。"
    "地保敲锣，嘱咐店家勿高抬物价，以方便过路的旅行团师生。"
    "而后，又三十里至曲靖。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月23日")
    "4月23日，出曲靖县城南门，沿曲陆公路（自曲靖至陆良）南行三十里。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月24日")
    "4月24日，昨夜大风雨，气温大降。行七十五里至马龙。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月25日")
    "4月25日，九十二里至易隆。"
    hide screen image_credit
    hide screen date_label

    scene lvxingtuan
    show screen image_credit("图片来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月26日")
    "4月26日，七十里至杨林。"
    hide screen image_credit
    hide screen date_label

    scene yn3
    show screen image_credit("图片：《旅行团到达大板桥镇》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月27日")
    "4月27日，由杨林经长坡入昆明境，"
    "遇大雨，全日行六十里抵宿大板桥（昆明东乡大镇）。"
    scene black
    show wnl at truecenter
    show screen image_credit("图片：《小憩片刻的闻一多（左）与李继侗（右）》\n来源：《中国教育史上的一次创举》")
    "此时，闻一多和李继侗二人胡须均已留得很长。"
    "此前二人曾相约抗战胜利后再剃掉。"
    "但李继侗“晚节”不终，到昆明不久就剃掉了。"
    hide screen image_credit
    hide screen date_label

    with dissolve
    jump chapter4

    return



image yn4:
    "images/Yunnan/旅行团在贤园做进城准备.jpg"

image yn5:
    "images/Yunnan/欢迎联大同学徒步到昆明的横幅.jpg"

image yn6:
    "images/Yunnan/梅贻琦代表联大师生向旅行团致欢迎词.jpg"

image yn7:
    "images/Yunnan/湘黔滇旅行团抵达昆明.jpg"

image end:
    "images/湘黔滇旅行团行军路线图（杨启元绘）.jpg"

image gp1:
    "images/gp/湘黔滇旅行团一大队一中队三分队队员合影.jpg"

image gp2:
    "images/gp/湘黔滇旅行团一大队二中队四分队队员合影.jpg"

image gp3:
    "images/gp/湘黔滇旅行团一大队三中队九分队队员合影.jpg"

image gp4:
    "images/gp/湘黔滇旅行团二大队一中队一分队队员合影.jpg"

image gp5:
    "images/gp/湘黔滇旅行团二大队二中队五分队队员在云南曲靖的合影.jpg"

image gp6:
    "images/gp/湘黔滇旅行团二大队三中队九分队队员于贵州安顺孔庙合影.jpg"

label chapter4:
    play music "audio/满江红.mp3" fadein 1.0 

    scene black
    
    show text "{size=72}{color=#f4e4bc}长征的最后一天{/color}{/size}" at truecenter with dissolve
    
    pause
    
    hide text with dissolve

    scene yn4
    show screen image_credit("图片：《旅行团在贤园做进城准备》\n来源：《国立西南联合大学图史》")
    show screen date_label("1938年4月28日")
    "1938年，4月28日，旅行团步行四十里抵达昆明。"
    "在状元楼外四公里的贤园稍作休息，午后整队出发与校方汇合。"
    scene yn5
    show screen image_credit("图片：《欢迎联大同学徒步到昆明的横幅》\n来源：《国立西南联合大学图史》")
    "路上，能看到与西南联大同样从北平到长沙又到昆明的“国立中央研究院同仁”"
    "打出的“欢迎联大同学徒步到昆明”的横幅。"
    "梅贻琦校长及校中首脑均来欢迎湘黔滇旅行团，并有人献花。"
    scene yn6
    show screen image_credit("图片：《梅贻琦代表联大师生向旅行团致欢迎词》\n来源：《国立西南联合大学图史》")
    "而后旅行团于雨中聆训并留下合影。"
    scene yn7
    show screen image_credit("图片：《湘黔滇旅行团抵达昆明》\n来源：《国立西南联合大学图史》")
    "至此，湘黔滇旅行团完成从长沙至昆明的长征，抵达联大终点。"
    hide screen image_credit
    hide screen date_label
    
    scene end
    show screen image_credit("图片：《湘黔滇旅行团行军路线图（杨启元绘）》\n来源：《国立西南联合大学图史》")
    "从长沙到昆明，全程共计{color=#ff0000}三千五百华里{/color}，即{color=#ff0000}一千六百六十三点六公里{/color}。"
    "除去乘船乘车外，实际步行距离无确切记录，大约二千六百华里。"
    "自2月20日至4月28日，耗时共六十八天。"
    "除中间乘船乘车或休息或阻滞外，实际走了四十天，每天平均{color=#ff0000}约六十五里（32.5千米）{/color}。"
    hide screen image_credit
    hide screen date_label
    
    scene gp1
    with Fade(1.0, 0, 1.0)
    show screen image_credit("图片：《湘黔滇旅行团一大队一中队三分队队员合影》\n来源：《国立西南联合大学图史》")
    "这段烽火岁月已然远去，但湘黔滇旅行团的足迹从未被遗忘。"
    hide screen image_credit

    scene gp2
    with Fade(1.0, 0, 1.0)
    show screen image_credit("图片：《湘黔滇旅行团一大队二中队四分队队员合影》\n来源：《国立西南联合大学图史》")
    "他们翻过三省的崇山峻岭，历经早春连绵的阴雨，"
    hide screen image_credit

    scene gp3
    with Fade(1.0, 0, 1.0)
    show screen image_credit("图片：《湘黔滇旅行团一大队三中队九分队队员合影》\n来源：《国立西南联合大学图史》")
    "踏过湿滑难行的泥泞，横渡湍急的江流。"
    hide screen image_credit

    scene gp4
    with Fade(1.0, 0, 1.0)
    show screen image_credit("图片：《湘黔滇旅行团二大队一中队一分队队员合影》\n来源：《国立西南联合大学图史》")
    "以青春之躯，在绝境中坚守，在跋涉中成长，"
    hide screen image_credit

    scene gp5
    with Fade(1.0, 0, 1.0)
    show screen image_credit("图片：《湘黔滇旅行团二大队二中队五分队队员在云南曲靖的合影》\n来源：《国立西南联合大学图史》")
    "用顽强与坚毅，延续着民族教育与文化的火种，也点燃了中华民族复兴的希望。"
    hide screen image_credit

    scene gp6
    with Fade(1.0, 0, 1.0)
    show screen image_credit("图片：《湘黔滇旅行团二大队三中队九分队队员于贵州安顺孔庙合影》\n来源：《国立西南联合大学图史》")
    "“湘黔滇旅行团”也成为西南联大精神的重要组成部分，联大在滇八年艰难办学历程也由此拉开序幕。"
    hide screen image_credit

    with dissolve
    jump chapter5

    return

label chapter5:

    scene black

    window hide

    show text "{size=58}{color=#f4e4bc}关于本游戏{/color}{/size}\n\n{size=32}{color=#e8dcc8}本项目为香港岭南大学MA Digital History in Global Asia Capstone Project{/color}{/size}\n\n{size=32}{color=#c4b8a4}由AI工具辅助游戏制作和艺术化创作{/color}{/size}\n{size=32}{color=#c4b8a4}主线剧情根据吴征镒日记进行改编{/color}{/size}\n{size=32}{color=#c4b8a4}辅以其他旅行团成员的日记、信件等作为补充史料{/color}{/size}\n\n{size=38}{color=#f4e4bc}作者：陈以凡{/color}{/size}\n{size=38}{color=#f4e4bc}指导老师：安博{/color}{/size}" at truecenter with dissolve

    pause

    hide text with Fade(0, 0, 1.0)

    # 第二页：参考文献
    show screen credits_page2 with dissolve

    pause

    hide screen credits_page2 with dissolve

    return

    