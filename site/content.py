# Texts of the website's pages. [[key]] is a menu name taken from the app (site/app-strings.json), so it always matches the app.
# Blocks: ('p',t) ('note',t) ('h',t) ('ul',[..]) ('ol',[..]) ('table',[head],[rows]) ('img',file,alt) ('cta',)
NIKON='https://nikonimglib.com/snbr/onlinehelp/en/'
UI={
'zh-TW':dict(features='功能',cameras='支援機型',guides='第一次連線',help='說明',menu='☰ 選單',find='查機型',updates='更新內容',compare='和 SnapBridge 比較',contact='聯絡',download='下載',home='首頁',
 get='到 Google Play 下載',more='繼續看',free='全功能免費至 2027 年 2 月 28 日（含當日）。',steps='步驟',related='相關的指南',
 conn='連線教學',topics='拍攝和整理照片',privacy='隱私權政策',manual='完整使用手冊',
 foot='AeroCam 是獨立開發的 App，與 Nikon 公司無關，也未獲其認可。Nikon、NIKKOR 和 SnapBridge 是其擁有者的商標。',
 guidesTitle='第一次連線',guidesLead='輸入你的機型，照三個步驟做。',
 guideDesc='Nikon 相機連到 Android 手機的步驟：藍牙、一鍵 Wi‑Fi、手機熱點、USB、FTP，以及無卡拍攝、記憶卡備份和套用色調。'),
'en':dict(features='Features',cameras='Cameras',guides='Connect',help='Help',menu='☰ Menu',find='Cameras',updates='What’s new',compare='vs SnapBridge',contact='Contact',download='Download',home='Home',
 get='Get it on Google Play',more='Read more',free='All features are free through 28 February 2027.',steps='Steps',related='Related guides',
 conn='Connecting your camera',topics='Shooting and sorting photos',privacy='Privacy policy',manual='Full manual (Chinese)',
 foot='AeroCam is an independent app, not affiliated with or endorsed by Nikon. Nikon, NIKKOR and SnapBridge are trademarks of their owners.',
 guidesTitle='Connect your camera',guidesLead='Type your model and follow three steps.',
 guideDesc='How to connect a Nikon camera to an Android phone: Bluetooth, one-tap Wi‑Fi, phone hotspot, USB and FTP, plus shooting without a card, card backup and color styles.'),
}
# Connection guides: slug, app tab key, steps (text, pictures), checks. The same order as the app's own guide.
CONN=[
('bluetooth','guide_tab_bt',[('guide_bt_1',),('guide_bt_2','bt_pair_dialog'),('guide_bt_3','bt_camera_menu','bt_camera_waiting'),('guide_bt_4','bt_phone_code','bt_camera_code'),('guide_bt_5','bt_camera_waking')],['guide_chk_bt_on','guide_chk_bt_snapbridge','guide_chk_bt_perm']),
('camera-wifi','guide_tab_camera_ap',[('guide_ap_1',),('guide_ap_2','wifi_methods'),('guide_ap_3','ap_password'),('guide_ap_4',)],['guide_chk_ap_paired','guide_chk_ap_card','guide_chk_ap_name']),
('hotspot','guide_tab_hotspot',[('guide_hs_1',),('guide_wifi_add','add_camera_sheet'),('guide_hs_model','wifi_pair_step1_hotspot','wifi_pair_step2_hotspot'),('guide_cam_profile','cam_network_settings','cam_create_profile'),('guide_cam_join_hotspot','cam_search_wifi','cam_select_network','cam_wifi_password','cam_ip_auto','cam_wizard_pair'),('guide_confirm','wifi_pair_step3_found','wifi_pair_camera_code','wifi_pair_step4'),('guide_cam_type','camera_connection_type'),('guide_cam_on','cam_menu_connect_pc')],['guide_chk_pc_on','guide_chk_icon','guide_chk_hotspot_name','guide_chk_no_card','guide_chk_restart']),
('same-wifi','guide_tab_same_wifi',[('guide_wf_1',),('guide_wifi_add','add_camera_sheet'),('guide_wf_model','wifi_pair_step1_same_wifi'),('guide_cam_profile','cam_network_settings','cam_create_profile'),('guide_cam_join_wifi','cam_search_wifi','cam_select_network','cam_wifi_password','cam_ip_auto','cam_wizard_pair'),('guide_confirm','wifi_pair_step3_found','wifi_pair_camera_code','wifi_pair_step4'),('guide_cam_type','camera_connection_type'),('guide_cam_on','cam_menu_connect_pc')],['guide_chk_pc_on','guide_chk_icon','guide_chk_same_net','guide_chk_public','guide_chk_no_card','guide_chk_restart']),
('usb','guide_tab_usb',[('guide_usb_1',),('guide_usb_2','usb_permission'),('guide_usb_3','usb_connected_home')],['guide_chk_usb_cable','guide_chk_usb_allow','guide_chk_usb_wifi']),
('ftp','guide_tab_ftp',[('guide_ftp_1','ftp_running'),('guide_ftp_2','ftp_menu','ftp_create_profile'),('guide_ftp_3','ftp_manual','ftp_manual_wireless'),('guide_ftp_4','ftp_ssid','ftp_wifi_password'),('guide_ftp_5','ftp_manual_ftp','ftp_server','ftp_login'),('guide_ftp_6','ftp_connected')],['guide_chk_ftp_on','guide_chk_ftp_net','guide_chk_ftp_pasv']),
]
CONN_T={
'zh-TW':{
 'bluetooth':('用藍牙配對 Nikon 相機','第 1 步，共 2 步。這一步完成後會先收到縮小的 JPEG，下一步連上 Wi‑Fi 才會收原檔。'),
 'camera-wifi':('一鍵連上相機的 Wi‑Fi','第 2 步，共 2 步。手機用藍牙叫醒相機的 Wi‑Fi，再自己連過去，就能收原檔。'),
 'hotspot':('用手機熱點傳照片','在外面沒有 Wi‑Fi 時用。設定一次，之後相機開機就會自己連上手機。'),
 'same-wifi':('用家裡或工作室的 Wi‑Fi','手機和相機連同一台路由器，適合在室內長時間拍攝。'),
 'usb':('用 USB 線連接相機','步驟最少，適合傳影片和備份整張記憶卡。'),
 'ftp':('用相機內建的 FTP 傳送','相機自己把照片送到手機。適合相機的網路選單裡有 FTP 伺服器選項的機型。')},
'en':{
 'bluetooth':('Pair a Nikon camera over Bluetooth','Step 1 of 2. After this you get small JPEGs. Originals arrive once you connect Wi‑Fi in the next step.'),
 'camera-wifi':('Join the camera’s Wi‑Fi with one tap','Step 2 of 2. Your phone wakes the camera’s Wi‑Fi over Bluetooth and joins it, so originals can arrive.'),
 'hotspot':('Transfer over your phone’s hotspot','For when there’s no Wi‑Fi around. Set it up once and the camera joins your phone whenever it’s switched on.'),
 'same-wifi':('Use your home or studio Wi‑Fi','Phone and camera share one router. Good for long sessions indoors.'),
 'usb':('Connect with a USB cable','The fewest steps. Best for videos and for backing up a whole card.'),
 'ftp':('Send with the camera’s own FTP','The camera sends photos to your phone by itself. For cameras with an FTP server option in the Network menu.')},
}
TOPICS=[
('choose-connection',{
'zh-TW':('六種連線方式，該用哪一種？','照你現在的情況選，不用六種都設定。',[
 ('table',['你的情況','用這個','會收到什麼'],[
  ['剛裝好，想先試試看','藍牙','縮小的 JPEG，並同步時間和位置'],
  ['想快速看記憶卡、挑幾張下載','一鍵連線（相機 Wi‑Fi）','原檔。要先配對藍牙，相機要有記憶卡'],
  ['在外面，想邊拍邊收原檔','手機熱點','JPEG 和 RAW 原檔'],
  ['在家或工作室','同一個 Wi‑Fi','JPEG 和 RAW 原檔'],
  ['有影片，或要備份整張卡','USB 線','原檔和影片'],
  ['相機有 FTP 選項，想讓相機自己送','FTP','相機送出的檔案']]),
 ('h','建議的順序'),('ol',['先配對藍牙。','再設定一鍵連線，之後看記憶卡最方便。','常常邊拍邊傳原檔的話，再設定手機熱點。']),
 ('note','D750、D7200 這類沒有藍牙的機型，請看<a href="../camera-menu-wifi/">這篇教學</a>。')]),
'en':('Six ways to connect: which one?','Pick by what you’re doing. You don’t need to set up all six.',[
 ('table',['What you’re doing','Use','What you get'],[
  ['Just installed, want a quick try','Bluetooth','Small JPEGs, plus time and location sync'],
  ['Browsing the card and picking a few','One‑tap (camera Wi‑Fi)','Originals. Needs Bluetooth pairing first and a card in the camera'],
  ['Outdoors, receiving originals as you shoot','Phone hotspot','JPEG and RAW originals'],
  ['At home or in a studio','Same Wi‑Fi','JPEG and RAW originals'],
  ['Videos, or a full card backup','USB cable','Originals and videos'],
  ['Camera has FTP and should send by itself','FTP','Whatever the camera sends']]),
 ('h','A good order'),('ol',['Pair Bluetooth first.','Then set up one‑tap. It’s the easiest way to look at the card.','If you often receive originals while shooting, add the phone hotspot.']),
 ('note','Cameras without Bluetooth, such as the D750 and D7200: follow <a href="../camera-menu-wifi/">this guide</a>.')])}),
('camera-menu-wifi',{
'zh-TW':('沒有藍牙的相機，用 Wi‑Fi 連接','適合 D750、D7200、D5500、D5300。',[
 ('ol',['在相機選單打開 Wi‑Fi。','在 AeroCam 首頁按右上角「＋」，選「[[home_add_wifi_camera]]」，再選你的機型。','按「連線」，從清單點相機的 Wi‑Fi。相機有設密碼才需要輸入。','連上後打開「[[nav_gallery]] → [[gal_tab_card]]」，選照片下載。']),
 ('h','連不上時'),('ul',['確認相機的 Wi‑Fi 還開著，有些相機閒置一段時間會自動關閉。','也可以在手機的 Wi‑Fi 設定連上「Nikon_WU」開頭的網路，再回到 AeroCam。']),
 ('note','這類相機的 Wi‑Fi 比較慢，用 D750 測試時一張 JPEG 約 20 秒。照片多的話，請用 USB 線。')]),
'en':('Connect a camera without Bluetooth over Wi‑Fi','For the D750, D7200, D5500 and D5300.',[
 ('ol',['Turn on Wi‑Fi in the camera’s menu.','On AeroCam’s Home, tap + at the top right, choose [[home_add_wifi_camera]] and pick your model.','Tap Connect and choose the camera’s Wi‑Fi from the list. You only need a password if the camera has one.','Once connected, open [[nav_gallery]] → [[gal_tab_card]] and download the photos you want.']),
 ('h','If it won’t connect'),('ul',['Check the camera’s Wi‑Fi is still on. Some cameras switch it off after a while.','You can also join the network starting with Nikon_WU in your phone’s Wi‑Fi settings, then return to AeroCam.']),
 ('note','Wi‑Fi on these cameras is slow. On a D750, one JPEG took about 20 seconds. For many photos, use a USB cable.')])}),
('raw-or-jpeg',{
'zh-TW':('手機要收 RAW，還是只收 JPEG？','RAW 一張常常超過 20 MB。先決定手機要存什麼，傳得快，也不占空間。',[
 ('p','到「[[nav_settings]] → [[set_cat_receive]] → [[set_receive_type]]」選擇：'),
 ('table',['選項','適合'],[['[[rt_preset_jpg]]','現場看照片、馬上分享。RAW 留在記憶卡'],['[[rt_preset_jpg_raw]]','要在手機上修 RAW'],['[[rt_preset_all]]','照片和影片都要'],['[[rt_preset_custom]]','自己勾選檔案類型']]),
 ('h','只拍 RAW，也能快速收到照片'),('p','打開「[[rt_raw_as_jpeg]]」。相機會在每個 RAW 裡放一張全尺寸 JPEG，AeroCam 只取這一張，通常 2～5 MB。快門、光圈、鏡頭和日期都會保留。'),
 ('note','沒插記憶卡時一律存原檔，因為手機上的是唯一一份。'),
 ('h','之後才想要 RAW？'),('p','打開「[[nav_gallery]] → [[gal_tab_card]]」，選那幾張下載就好。')]),
'en':('RAW on your phone, or just JPEG?','A RAW is often over 20 MB. Deciding what the phone keeps makes transfers faster and saves space.',[
 ('p','Go to [[nav_settings]] → [[set_cat_receive]] → [[set_receive_type]] and choose:'),
 ('table',['Option','Good for'],[['[[rt_preset_jpg]]','Checking and sharing right away. RAWs stay on the card'],['[[rt_preset_jpg_raw]]','Editing RAW on the phone'],['[[rt_preset_all]]','Photos and videos'],['[[rt_preset_custom]]','Picking file types yourself']]),
 ('h','Shooting RAW only? You can still get photos quickly'),('p','Turn on [[rt_raw_as_jpeg]]. The camera puts a full-size JPEG inside every RAW, and AeroCam takes just that, usually 2–5 MB. Shutter speed, aperture, lens and date are kept.'),
 ('note','With no memory card, originals are always saved, because the phone holds the only copy.'),
 ('h','Want the RAW later?'),('p','Open [[nav_gallery]] → [[gal_tab_card]] and download just those.')])}),
('camera-off',{
'zh-TW':('相機關機，也能看照片和下載','部分較新的機型可以用，要先在相機開啟「關機時上載」。',[
 ('h','先在相機上打開這個設定'),('ol',['按 MENU，進入網路選單 → 連接至智慧型裝置。','把「關機時上載」打開。','在 AeroCam 設定好一鍵連線（相機 Wi‑Fi）。']),
 ('p','之後相機關機時，在首頁點 Wi‑Fi 連線，就能打開相機相簿看照片和下載。'),
 ('h','哪些相機可以'),('p','網路選單裡有「關機時上載」的較新機型，例如 Zf、Z8、Z6III。較舊的機型（例如 Z6、Z6II）沒有這個選項。'),
 ('h','要注意'),('ul',['只適用相機自己的 Wi‑Fi。','沒有打開這個設定，相機一關機 Wi‑Fi 就會斷。','關機時不能刪除照片，要先打開相機電源。'])]),
'en':('Browse and download with the camera off','On some newer models, once Upload while off is turned on in the camera.',[
 ('h','Turn this on in the camera first'),('ol',['Press MENU and open Network menu → Connect to smart device.','Turn on Upload while off.','Set up one‑tap (camera Wi‑Fi) in AeroCam.']),
 ('p','From then on, with the camera off, connect from Wi‑Fi on Home and open the camera’s gallery to browse and download.'),
 ('h','Which cameras'),('p','Newer models with Upload while off in the Network menu, such as the Zf, Z8 and Z6III. Older ones such as the Z6 and Z6II don’t have it.'),
 ('h','Good to know'),('ul',['It only works over the camera’s own Wi‑Fi.','With the option off, Wi‑Fi drops as soon as the camera is switched off.','You can’t delete photos while the camera is off. Switch it on first.'])])}),
('no-card',{
'zh-TW':('沒插記憶卡，也能拍','照片直接存到手機。用相機自己的 Wi‑Fi 連線時不能用。',[
 ('img','nocard-home.jpg','首頁顯示照片只存手機'),
 ('ol',['用 USB 線、手機熱點或同一個 Wi‑Fi 連上相機。','用 Wi‑Fi 時，相機的連線類型要選「相機控制」。','在相機選單允許沒插卡時釋放快門。','按快門，照片會直接傳到手機。']),
 ('p','把卡插回去，會自動改回存在卡上。有插卡時也想只存手機，到「[[nav_settings]] → [[set_cat_shoot]] → [[set_capture_destination]]」選「[[set_dest_phone_only]]」。'),
 ('h','要注意'),('ul',['手機上是唯一一份，重要的照片請盡快備份。','每張都要等傳到手機，連拍會變慢。','沒插卡不能錄影。','一鍵連線（相機 Wi‑Fi）不支援無卡拍攝。'])]),
'en':('Shoot with no memory card','Photos go straight to your phone. Not available over the camera’s own Wi‑Fi.',[
 ('img','nocard-home.jpg','Home shows photos are saved to the phone only'),
 ('ol',['Connect the camera by USB cable, phone hotspot or the same Wi‑Fi.','Over Wi‑Fi, set the camera’s connection type to Camera control.','In the camera’s menu, allow the shutter to release with no card.','Press the shutter. The photo goes straight to your phone.']),
 ('p','Put a card back in and saving returns to the card. To save to the phone only even with a card, go to [[nav_settings]] → [[set_cat_shoot]] → [[set_capture_destination]] and choose [[set_dest_phone_only]].'),
 ('h','Good to know'),('ul',['Your phone holds the only copy, so back up important photos soon.','Each shot waits for its transfer, so bursts are slower.','You can’t record video without a card.','One‑tap (camera Wi‑Fi) doesn’t support shooting without a card.'])])}),
('styles',{
'zh-TW':('先在照片上試色調，再寫進相機','用自己拍的照片預覽 .np3 色調，喜歡的再存到相機。',[
 ('img','np3.jpg','在照片上預覽 .np3 色調'),
 ('ol',['打開手機相簿裡的一張照片，按編輯，再選「[[edit_tab_np3]]」。','匯入你的 .np3 檔，點不同的色調比較。按住照片可以看原本的樣子。','喜歡就儲存照片，或按「[[styles_write_to_camera]]」存進相機的自訂 C1–C9。']),
 ('note','用 NEF 預覽比較準。JPEG 已經有相機原本的色調，再套一次顏色和對比會變重。'),
 ('p','手機上的預覽很接近相機的結果，但不會完全一樣。')]),
'en':('Try a color style on a photo, then put it in the camera','Preview .np3 styles on your own photos and keep the ones you like.',[
 ('img','np3.jpg','Previewing an .np3 style on a photo'),
 ('ol',['Open a photo on your phone, tap Edit and choose [[edit_tab_np3]].','Import your .np3 files and tap through them. Hold the photo to see the original.','Save the photo, or tap [[styles_write_to_camera]] to store the style in one of the camera’s custom slots, C1–C9.']),
 ('note','A NEF gives a truer preview. A JPEG already has the camera’s own look, so a style on top makes color and contrast heavier.'),
 ('p','The phone’s preview is close to the camera’s result, but not identical.')])}),
('backup',{
'zh-TW':('把整張記憶卡備份到手機','旅行時不用帶電腦，也能多留一份。',[
 ('ol',['用 USB 線接上相機。用 Wi‑Fi 也可以，但會慢很多。','打開相機相簿，選「[[backup_title]]」。','選範圍（整張卡、今天、最近 7 天或自訂）和檔案類型。','看一下預估時間和手機空間，再開始。']),
 ('p','已經在手機上的檔案會跳過。中途斷線，下次連上同一台相機時可以繼續。'),
 ('h','備份後要不要從相機刪除？'),('p','備份完整、沒有失敗時，才會出現刪除選項。AeroCam 會先把手機上的檔案和相機的資料比對一致，刪除前再請你確認兩次。'),
 ('note','刪除後無法復原。建議先把照片再存一份到別的地方。')]),
'en':('Back up a whole memory card to your phone','A second copy while travelling, no laptop needed.',[
 ('ol',['Connect the camera by USB cable. Wi‑Fi works too, but is much slower.','Open the camera’s gallery and choose [[backup_title]].','Choose what to include (whole card, today, last 7 days or custom) and the file types.','Check the estimated time and free space, then start.']),
 ('p','Files already on the phone are skipped. If the connection drops, you can carry on the next time you connect the same camera.'),
 ('h','Deleting from the camera afterwards'),('p','The option only appears after a complete backup with no failures. AeroCam first checks the phone’s files match the camera’s, then asks you to confirm twice.'),
 ('note','Deleting can’t be undone. Keep another copy somewhere else first.')])}),
('panorama-and-shake',{
'zh-TW':('全景拼貼和搖搖樂（實驗功能）','拍好幾張，直接在手機上合成一張。',[
 ('p','兩個功能都在「[[nav_remote]] → [[shoot_button]]」裡。'),
 ('h','拼貼：拍一張更寬的照片'),('ol',['選格子，例如 3×3，再選重疊多少。建議 30%。','按「開始」，從左上角開始拍。畫面會顯示半透明的邊，讓你對準下一張。','拍完按「[[pano_finish]]」，再按「[[pano_stitch]]」。']),
 ('p','近處的東西、白牆和沒有雲的天空不容易接起來。'),
 ('h','搖搖樂：合成一張雜訊較少的照片'),('ol',['選 4 張或 8 張。','拿穩相機，按「開始」。','拍完會自動合成。']),
 ('p','適合光線暗、畫面不太會動的場景。走動的人可能會留下殘影。'),
 ('note','這兩個功能還在實驗階段。原本的照片都會留著，合成不理想也不會弄丟。')]),
'en':('Panorama and Shake (experimental)','Take several photos and combine them on your phone.',[
 ('p','Both are under [[nav_remote]] → [[shoot_button]].'),
 ('h','Panorama: a wider picture'),('ol',['Choose a grid, such as 3×3, and how much the photos overlap. 30% is a good start.','Tap Start and begin at the top left. A see-through edge helps you line up the next photo.','When you’re done, tap [[pano_finish]], then [[pano_stitch]].']),
 ('p','Close objects, plain walls and cloudless sky are hard to join.'),
 ('h','Shake: one photo with less noise'),('ol',['Choose 4 or 8 photos.','Hold the camera steady and tap Start.','The photos are merged when the last one is in.']),
 ('p','Best in low light with little movement. People walking through can leave ghosts.'),
 ('note','Both are still experimental. Your original photos are kept, so a poor merge loses nothing.')])}),
('share',{
'zh-TW':('用 QR Code 把照片給朋友','對方不用裝 App，也不用帳號。',[
 ('img','qr.jpg','QR Code 分享畫面'),
 ('ol',['在手機相簿選照片，按分享，選 QR Code。','請朋友連上你的手機熱點，或同一個 Wi‑Fi。','朋友用相機掃 QR Code，就能在瀏覽器看照片和下載。']),
 ('ul',['照片直接從你的手機傳過去，不經過網路上的伺服器。','可以加 4 位數密碼。30 分鐘後會自動停止。','JPEG 的位置資訊預設會拿掉。RAW 會原樣分享，可能含有位置。']),
 ('note','咖啡廳和飯店的 Wi‑Fi 常會擋住手機互連，請改用手機熱點。')]),
'en':('Give photos to friends with a QR code','No app and no account needed on their side.',[
 ('img','qr.jpg','The QR code sharing screen'),
 ('ol',['Select photos on your phone, tap Share and choose the QR code.','Ask your friend to join your phone’s hotspot, or the same Wi‑Fi.','They scan the code and can view and download the photos in a browser.']),
 ('ul',['Photos go straight from your phone, not through a server on the internet.','You can add a 4-digit code. Sharing stops by itself after 30 minutes.','Location is removed from JPEGs unless you keep it. RAWs are shared as they are and may contain it.']),
 ('note','Café and hotel Wi‑Fi often keeps phones from reaching each other. Use your hotspot instead.')])}),
]
# Feature page: id, title, text, points, picture, guides
FEATURES={
'zh-TW':('AeroCam 有哪些功能','從按下快門，到照片進手機、調整、分享。點你想做的事：',[
 ('receive','邊拍邊傳','按下快門，照片就到手機。可以在背景接收，螢幕關著也行。',['六種連線方式，斷線後會補收還沒傳完的照片','可以跳過這張、暫停，再恢復','RAW 可以只取裡面的全尺寸 JPEG','手機空間不足時先停下來，照片留在相機'],'roll.jpg',['choose-connection','raw-or-jpeg']),
 ('card','相機相簿','不用拔卡，直接在手機上看記憶卡。',['放大檢查對焦，再決定要不要下載','兩個卡槽都看得到','下載時可以切到其他分頁','部分機型關機時也能看，要先開啟「關機時上載」'],None,['camera-off','backup']),
 ('remote','遠端拍攝','手機就是相機的螢幕，也是遙控器。',['調快門、光圈、ISO、白平衡，點畫面對焦','峰值對焦、斑馬紋、直方圖、水平儀','B 門、間隔定時、包圍曝光、對焦位移','透過 Wi‑Fi 遠端拍攝，需要連接至電腦選單裡有「連線類型」的較新機型。其他機型請用 USB'],'remote.jpg',['panorama-and-shake','no-card']),
 ('color','色調和編輯','用自己的照片試色調，滿意再寫進相機。',['預覽 .np3，寫入自訂 C1–C9','曝光、對比、亮部、暗部、裁切'],'np3.jpg',['styles']),
 ('share','分享','朋友掃 QR Code 就能拿到照片。',['可以加密碼，30 分鐘後自動停止','多張會打包成 zip'],'qr.jpg',['share']),
 ('daily','日常使用','設定好之後，就不太需要管它。',['拍的照片自動加上位置','多台相機都能管，點相機名稱就能切換','首頁看得到電量、鏡頭和記憶卡空間','深色、星空等介面主題，15 種語言'],None,['bluetooth'])]),
'en':('What AeroCam can do','From pressing the shutter to a photo on your phone, adjusted and shared. Jump to what you need:',[
 ('receive','Transfer as you shoot','Press the shutter and the photo is on your phone. It works in the background, even with the screen off.',['Six ways to connect. Unfinished photos are picked up after a dropped connection','Skip a photo, pause and resume','Save just the full-size JPEG inside a RAW','Waits when the phone is full, and the photos stay on the camera'],'roll.jpg',['choose-connection','raw-or-jpeg']),
 ('card','Camera gallery','See the memory card on your phone without taking it out.',['Zoom in to check focus before you download','Both card slots','Switch tabs while photos download','Works with the camera off on some models, once Upload while off is turned on'],None,['camera-off','backup']),
 ('remote','Remote shooting','Your phone becomes the camera’s screen and its remote.',['Set shutter speed, aperture, ISO and white balance, and tap to focus','Focus peaking, zebras, histogram and level','Bulb, interval, bracketing and focus shift','Over Wi‑Fi it needs a newer camera with Connection type in its Connect to computer menu. For others, use USB'],'remote.jpg',['panorama-and-shake','no-card']),
 ('color','Color and editing','Try a style on your own photo, then put it in the camera.',['Preview .np3 files and write them to custom slots C1–C9','Exposure, contrast, highlights, shadows and crop'],'np3.jpg',['styles']),
 ('share','Sharing','Friends scan a QR code to get the photos.',['Optional code, and it stops by itself after 30 minutes','Several photos are packed into a zip'],'qr.jpg',['share']),
 ('daily','Every day','Once it’s set up, you can mostly forget about it.',['Photos get their location automatically','Keep several cameras and switch by tapping the name','Battery, lens and card space on Home','Dark, night-sky and other themes, in 15 languages'],None,['bluetooth'])]),
}
COMPARE={
'zh-TW':('AeroCam 和 SnapBridge，怎麼選？','SnapBridge 是 Nikon 官方的免費 App。兩個可以都裝，這裡列出實際差別。',[
 ('note','兩個可以都裝，同一台相機一次只用一個 App。換用 AeroCam 的藍牙前，要先在 SnapBridge 刪除相機，再到手機的藍牙設定取消配對。之後想換回去，需要重新配對。'),
 ('table',['','SnapBridge','AeroCam'],[
  ['邊拍邊傳','自動下載 JPEG 或 HEIF，尺寸約 200 萬像素；部分相機可以選 800 萬。不會自動下載 RAW 和影片。','用 Wi‑Fi 或 USB 自動接收原檔，JPEG 和 RAW 都可以。用藍牙時收縮小的 JPEG。'],
  ['挑照片下載','可以下載原檔。能不能下載 RAW 看機型。','可以下載 JPEG 和 RAW 原檔。'],
  ['遠端拍攝','可以調快門、光圈、ISO、白平衡，也能錄影。','除了這些設定，還有峰值對焦、斑馬紋、直方圖、包圍曝光和間隔定時。'],
  ['更新相機韌體','支援的機型可以。','不行，請用 SnapBridge 或電腦。'],
  ['Nikon Imaging Cloud','可以連接。','不支援。'],
  ['手機','Android 和 iPhone','只有 Android 10 以上'],
  ['費用','免費','免費下載。全功能免費至 2027 年 2 月 28 日（含當日）']]),
 ('p',f'SnapBridge 的內容根據 Nikon 官方說明：<a href="{NIKON}downloading_pictures_as_they_are_taken_10.html">自動下載</a>、<a href="{NIKON}downloading_selected_pictures_12.html">選片下載</a>、<a href="{NIKON}remote_photography_with_live_view_17.html">遠端拍攝</a>、<a href="{NIKON}compatible_cameras_44.html">支援機型</a>。2027 年 1 月 2 日查閱，功能依機型和版本不同。'),
 ('h','SnapBridge 比較適合'),('ul',['你用 iPhone。','主要想自動收小圖，也願意手動挑原檔。','要更新相機韌體，或使用 Nikon Imaging Cloud。']),
 ('h','AeroCam 比較適合'),('ul',['想邊拍邊把原檔收到手機，包含 RAW。','想用手機當監看螢幕，或需要更多拍攝工具。','偶爾會忘記帶記憶卡。']),
 ]),
'en':('AeroCam or SnapBridge?','SnapBridge is Nikon’s own free app. You can have both, and here is how they differ.',[
 ('note','You can install both, but use one app at a time with each camera. Before pairing with AeroCam, delete the camera in SnapBridge and unpair it in the phone’s Bluetooth settings. To go back, you’ll need to pair again.'),
 ('table',['','SnapBridge','AeroCam'],[
  ['Transfer as you shoot','Auto-downloads JPEG or HEIF at about 2 megapixels, or 8 on some cameras. RAW and video aren’t auto-downloaded.','Receives originals over Wi‑Fi or USB, both JPEG and RAW. Over Bluetooth you get small JPEGs.'],
  ['Pick and download','Originals are available. RAW depends on the camera.','JPEG and RAW originals.'],
  ['Remote shooting','Shutter speed, aperture, ISO and white balance, plus video recording.','Those settings plus focus peaking, zebras, histogram, bracketing and interval shooting.'],
  ['Camera firmware updates','Yes, on supported cameras.','No. Use SnapBridge or a computer.'],
  ['Nikon Imaging Cloud','Yes.','No.'],
  ['Phones','Android and iPhone','Android 10 or later only'],
  ['Price','Free','Free to download. All features are free through 28 February 2027']]),
 ('p',f'SnapBridge details come from Nikon’s help pages: <a href="{NIKON}downloading_pictures_as_they_are_taken_10.html">auto download</a>, <a href="{NIKON}downloading_selected_pictures_12.html">selected downloads</a>, <a href="{NIKON}remote_photography_with_live_view_17.html">remote photography</a> and <a href="{NIKON}compatible_cameras_44.html">compatible cameras</a>. Checked on 2 January 2027. Features vary by camera and version.'),
 ('h','SnapBridge suits you better if'),('ul',['You use an iPhone.','You mostly want small photos automatically and don’t mind picking originals by hand.','You need firmware updates or Nikon Imaging Cloud.']),
 ('h','AeroCam suits you better if'),('ul',['You want originals on your phone as you shoot, RAW included.','You want your phone as a monitor, or more shooting tools.','You sometimes forget your memory card.']),
 ]),
}
# Cameras: group, models, tested. Groups follow AeroCamCore CameraModels.
CAMS=[('newer','Z9 Z8 Z6III Zf Z70 Z50II Z5II ZR'),('earlier','Z6II Z7II Z6 Z7 Z5 Z50 Zfc Z30 D6 D780'),('btwifi','D850 D500 D7500 D5600'),('wifi','D750 D7200 D5500 D5300'),('btonly','D3500 D3400'),('nowifi','Df D7100 D3300')]
TESTED=['Zf','D750']
NEXT=['Z70'] # not in the Store version's list yet
# g: group name, recommended way, other ways, remote shooting, guide, three steps
_Z=['從 Google Play 安裝 AeroCam。','在首頁按右上角「＋」配對藍牙，再點 Wi‑Fi，選「相機 Wi‑Fi（一鍵連線）」。第一次要輸入相機的 Wi‑Fi 密碼。','拍一張，原檔就會傳到手機。']
_E=['Install AeroCam from Google Play.','On Home, tap + at the top right to pair Bluetooth. Then tap Wi‑Fi and choose Camera Wi‑Fi (one tap). You enter the camera’s Wi‑Fi password the first time.','Take a photo. The original arrives on your phone.']
_ZO=['從 Google Play 安裝 AeroCam。','相機端用附的 USB 線或相容的資料線。插頭和手機不合時，加一個 OTG 轉接頭。接上後按「允許」。','打開相機相簿，選照片下載。']
_EO=['Install AeroCam from Google Play.','Use the camera’s own USB cable or a compatible data cable. If the plug doesn’t fit your phone, add an OTG adapter. Connect and tap Allow.','Open the camera’s gallery and download the photos you want.']
CAM_T={
'zh-TW':dict(title='支援機型',lead='輸入機型，看建議的連線方式和步驟。',label='輸入相機型號',search='例如 Zf、D750',which='是哪一台？',none='清單裡沒有這台。可以先試 USB 線：Nikon 和其他廠牌的部分機型都能匯入照片。',
 tested='已用實機測試',untested='已列出，還沒用實機測試',way='建議用：',open='看詳細步驟',all='看全部機型',unsure='我不知道型號，幫我選接法',ask='相機選單裡有哪一個？',
 kinds=[['newer','連接至智慧型裝置'],['wifi','只有 Wi‑Fi'],['nowifi','都沒有']],others='其他方式',remote='遠端拍攝',
 next='AeroCam 0.1.7 的機型清單還沒有這台，下一版會加入。現在請先用 USB 線。',
 honest='目前用 Zf 和 D750 實機測試過。其他機型是照選單和連線方式列出來的。你試過的話，請告訴我結果。',
 g={'newer':('較新的機型','藍牙配對＋一鍵 Wi‑Fi','手機熱點、同一個 Wi‑Fi、USB','Wi‑Fi 或 USB','bluetooth',_Z),
  'earlier':('較早的無線機型','藍牙配對＋一鍵 Wi‑Fi','手機熱點、同一個 Wi‑Fi、USB','USB','bluetooth',_Z),
  'btwifi':('有藍牙和 Wi‑Fi 的單眼','藍牙配對＋一鍵 Wi‑Fi','USB','依機型，請先試試看','bluetooth',_Z),
  'wifi':('只有 Wi‑Fi 的單眼','相機的 Wi‑Fi','USB，照片多時比較快','依機型，請先試試看','camera-menu-wifi',['從 Google Play 安裝 AeroCam。','在相機選單打開 Wi‑Fi。在 AeroCam 按右上角「＋」新增 Wi‑Fi 相機，再按「連線」。','打開相機相簿，選一張下載。']),
  'btonly':('只有藍牙的單眼','USB 線','藍牙','依機型，請先試試看','usb',_ZO,'沒有 Wi‑Fi，只有藍牙。要下載原檔，建議先試 USB 線。'),
  'nowifi':('機身沒有內建 Wi‑Fi','USB 線','選購的 WU‑1a 無線配接器還沒測試過','依機型，請先試試看','usb',_ZO,'機身沒有內建 Wi‑Fi，建議先試 USB 線。')},
 other='其他廠牌',otherT='Sony、Canon、富士等廠牌的部分機型，可以用 USB 線看照片、下載和備份。富士 X‑T50 和 Sony α6400 已經實測。自動傳輸和遠端拍攝只支援 Nikon。',
 check='連不上時，打開「[[nav_settings]]」裡的「[[camcheck_title]]」，把結果寄給我。',mean='你是指這台嗎？',notthese='都不是的話，可以先試 USB 線。',iphone='目前沒有 iPhone 版。AeroCam 只支援 Android 10 以上。',otherTitle='其他廠牌',otherTested='已用實機測試 USB 匯入',otherSome='部分機型可以用',otherOnly='只能用 USB 看照片、下載和備份，不支援自動傳輸和遠端拍攝。',otherSteps=['從 Google Play 安裝 AeroCam。','把相機的 USB 模式設成 MTP 或 PTP，用資料線接上手機，按「允許」。','打開相機相簿，選照片下載。'],otherHelp='連不上？看 USB 說明',contactBtn='回報你的機型'),
'en':dict(title='Supported cameras',lead='Type your model to see the best way to connect and the steps.',label='Type your camera model',search='For example Zf or D750',which='Which one?',none='That one isn’t on the list. Try a USB cable first: some models from Nikon and other brands can import photos that way.',
 tested='Tested on a real camera',untested='Listed, not tested on a real camera yet',way='Best way: ',open='See the detailed steps',all='All cameras',unsure='I don’t know the model. Help me choose',ask='Which of these is in the camera’s menu?',
 kinds=[['newer','Connect to smart device'],['wifi','Only Wi‑Fi'],['nowifi','Neither']],others='Other ways',remote='Remote shooting',
 next='It isn’t in the camera list in AeroCam 0.1.7 yet. The next version adds it. For now, use a USB cable.',
 honest='Tested on a real Zf and D750. The others are listed by their menus and connections. If you’ve tried one, please tell me how it went.',
 g={'newer':('Newer cameras','Bluetooth pairing + one‑tap Wi‑Fi','Phone hotspot, same Wi‑Fi, USB','Wi‑Fi or USB','bluetooth',_E),
  'earlier':('Earlier wireless cameras','Bluetooth pairing + one‑tap Wi‑Fi','Phone hotspot, same Wi‑Fi, USB','USB','bluetooth',_E),
  'btwifi':('DSLRs with Bluetooth and Wi‑Fi','Bluetooth pairing + one‑tap Wi‑Fi','USB','Depends on the model, so try it first','bluetooth',_E),
  'wifi':('DSLRs with Wi‑Fi only','The camera’s Wi‑Fi','USB, faster for many photos','Depends on the model, so try it first','camera-menu-wifi',['Install AeroCam from Google Play.','Turn on Wi‑Fi in the camera’s menu. In AeroCam, tap + at the top right to add a Wi‑Fi camera, then tap Connect.','Open the camera’s gallery and download a photo.']),
  'btonly':('DSLRs with Bluetooth only','USB cable','Bluetooth','Depends on the model, so try it first','usb',_EO,'This camera has Bluetooth but no Wi‑Fi. For originals, try a USB cable first.'),
  'nowifi':('No built-in Wi‑Fi','USB cable','The optional WU‑1a wireless adapter hasn’t been tested','Depends on the model, so try it first','usb',_EO,'This camera has no built-in Wi‑Fi. Try a USB cable first.')},
 other='Other brands',otherT='Some Sony, Canon, Fujifilm and other cameras can be browsed, downloaded and backed up over USB. The Fujifilm X‑T50 and Sony α6400 have been tested. Auto-transfer and remote shooting are Nikon only.',
 check='If it won’t connect, open [[camcheck_title]] in [[nav_settings]] and send me the result.',mean='Did you mean this one?',notthese='None of these? Try a USB cable first.',iphone='There’s no iPhone version yet. AeroCam needs Android 10 or later.',otherTitle='Other brands',otherTested='USB import tested on a real camera',otherSome='Works with some models',otherOnly='USB only: browse, download and back up. Auto-transfer and remote shooting aren’t supported.',otherSteps=['Install AeroCam from Google Play.','Set the camera’s USB mode to MTP or PTP, connect it to the phone with a data cable and tap Allow.','Open the camera’s gallery and download the photos you want.'],otherHelp='Won’t connect? See USB help',contactBtn='Report your camera'),
}
# Other brands tested over USB, and how people type them
OTHERS=[['Sony α6400',['a6400','α6400','ilce6400']],['Fujifilm X‑T50',['xt50']]]
# After the last step of a guide: title, text, next guide
AFTER={
'zh-TW':{'bluetooth':('下一步：連上相機 Wi‑Fi，收原檔','還差一步。藍牙只收縮小的 JPEG，原檔要用 Wi‑Fi 傳。','camera-wifi'),'camera-wifi':('拍一張，確認收到了','連上後按一次快門，再到「[[nav_gallery]]」看照片有沒有進來。有的話就設定好了。',None)},
'en':{'bluetooth':('Next: connect the camera’s Wi‑Fi for originals','One step to go. Bluetooth only brings small JPEGs. Originals travel over Wi‑Fi.','camera-wifi'),'camera-wifi':('Take a photo to check','Once connected, press the shutter and look in [[nav_gallery]]. If the photo is there, you’re all set.',None)},
}
USB_OLD={'zh-TW':'相機不是 USB‑C 的話（例如 D750、D3300），相機端用附的 USB 線或相容的資料線，再視手機接頭加 OTG 轉接頭。不是每種線和轉接頭都能用。','en':'If the camera doesn’t have USB‑C (the D750 or D3300, for example), use its own USB cable or a compatible data cable, plus an OTG adapter if your phone needs one. Not every cable and adapter works.'}
# The home page. scenes: title, text, link text, picture, page
HOME_T={
'zh-TW':dict(title='用 Nikon 拍照，原檔自動傳到 Android 手機。',sub='AeroCam 是 Nikon 相機的傳圖和遙控 App。邊拍邊收 JPEG、RAW，也能用手機挑照片、遠端拍攝。Android 10 以上，功能依機型不同。',cta='查我的相機',direct='直接下載',shot='同一張照片出現在 AeroCam 的手機相簿',
 findTitle='我的相機怎麼連？',sceneTitle='AeroCam 能做什麼？',allFeatures='看全部功能',
 does=[['套用色調','用自己的照片預覽 .np3，喜歡就寫進相機。','features/#color'],['QR Code 分享','朋友掃一下就能拿照片，不用裝 App。','features/#share'],['備份記憶卡','整張卡複製到手機，已有的照片會跳過。','guides/backup/'],['不插記憶卡拍照','照片直接存到手機。相機自己的 Wi‑Fi 不支援。','guides/no-card/'],['關機也能看照片','部分較新機型，要先打開「關機時上載」。','guides/camera-off/'],['更多拍攝方式','間隔定時、包圍曝光、B 門、對焦位移。','features/#remote'],['自動加上位置','用手機的 GPS 記錄照片在哪裡拍的。','features/#daily'],['全景和搖搖樂','多張照片在手機上合成一張。實驗功能。','guides/panorama-and-shake/']],
 scenes=[['拍完自動收原檔','邊拍邊傳，在背景也會繼續收。','怎麼自動接收','home','features/#receive','已在用 SnapBridge？看差別','snapbridge/'],['在手機挑照片','看相機記憶卡，只下載想要的。','怎麼挑照片','roll','features/#card'],['用手機遠端拍攝','看即時畫面、調設定、按快門。依機型用 Wi‑Fi 或 USB。','怎麼遠端拍攝','remote','features/#remote']],
 startTitle='開始使用',free='全功能免費至 2027 年 2 月 28 日（含當日，台灣時間）。',stuck='連不上？看說明',version='目前版本 0.1.7，看更新內容',
 faq='常見問題',helpLead='連不上時，先查你的機型，照步驟再試一次。還是不行，再到下面寫信給我。',helpLink='查我的相機'),
'en':dict(title='Shoot with Nikon. Get the original files automatically on Android.',sub='AeroCam is a transfer and remote control app for Nikon cameras. Receive JPEG and RAW as you shoot, pick photos and shoot from your phone. Android 10 or later. Features depend on the camera.',cta='Find my camera',direct='Download now',shot='The same photo in AeroCam’s gallery on the phone',
 findTitle='How do I connect my camera?',sceneTitle='What can AeroCam do?',allFeatures='See all features',
 does=[['Color styles','Preview .np3 files on your own photos, then write them to the camera.','features/#color'],['QR code sharing','Friends scan to get the photos. No app needed.','features/#share'],['Card backup','Copy a whole card to your phone. Photos already there are skipped.','guides/backup/'],['Shoot without a card','Photos go straight to your phone. Not over the camera’s own Wi‑Fi.','guides/no-card/'],['Browse with the camera off','Some newer models, once Upload while off is turned on.','guides/camera-off/'],['More ways to shoot','Interval, bracketing, bulb and focus shift.','features/#remote'],['Location added','Your phone’s GPS records where each photo was taken.','features/#daily'],['Panorama and Shake','Combine several photos into one on your phone. Experimental.','guides/panorama-and-shake/']],
 scenes=[['Get originals as you shoot','Photos arrive while you shoot, even in the background.','How receiving works','home','features/#receive','Using SnapBridge? Compare','snapbridge/'],['Pick photos on your phone','Browse the camera’s card and download only what you want.','How picking works','roll','features/#card'],['Shoot from your phone','See the live view, change settings and press the shutter. Over Wi‑Fi or USB, depending on the camera.','How remote shooting works','remote','features/#remote']],
 startTitle='Get started',free='All features are free through 28 February 2027 (Taiwan time).',stuck='Can’t connect? Get help',version='Current version 0.1.7. See what’s new',
 faq='Common questions',helpLead='If it won’t connect, look up your model and try the steps again. Still stuck? Write to me below.',helpLink='Find my camera'),
}
# The guides page: group title, guides
GROUPS={
'zh-TW':[('第一次無線連線',['bluetooth','camera-wifi']),('其他接法',['camera-menu-wifi','hotspot','same-wifi','usb','ftp','choose-connection']),('傳圖和備份',['raw-or-jpeg','camera-off','backup']),('拍攝技巧',['no-card','styles','panorama-and-shake']),('分享',['share'])],
'en':[('First wireless connection',['bluetooth','camera-wifi']),('Other ways to connect',['camera-menu-wifi','hotspot','same-wifi','usb','ftp','choose-connection']),('Transfers and backup',['raw-or-jpeg','camera-off','backup']),('Shooting',['no-card','styles','panorama-and-shake']),('Sharing',['share'])],
}
