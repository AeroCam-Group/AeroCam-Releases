# Texts of the website's pages. [[key]] is a menu name taken from the app (site/app-strings.json), so it always matches the app.
# Blocks: ('p',t) ('note',t) ('h',t) ('ul',[..]) ('ol',[..]) ('table',[head],[rows]) ('img',file,alt) ('cta',)
NIKON='https://nikonimglib.com/snbr/onlinehelp/en/'
UI={
'zh-TW':dict(features='功能',cameras='支援機型',guides='使用指南',compare='和 SnapBridge 比較',contact='聯絡',download='下載',home='首頁',
 get='到 Google Play 下載',more='繼續看',free='2027 年 2 月 28 日前所有功能都免費。',steps='步驟',related='相關的指南',
 conn='連線教學',topics='拍攝和整理照片',privacy='隱私權政策',manual='完整使用手冊',
 foot='AeroCam 是獨立開發的 App，與 Nikon 公司無關，也未獲其認可。Nikon、NIKKOR 和 SnapBridge 是其擁有者的商標。',
 guidesTitle='使用指南',guidesLead='第一次連線照著做就好。每一步都有相機畫面，相機畫面是用 Zf 拍的。',
 guideDesc='Nikon 相機連到 Android 手機的步驟：藍牙、一鍵 Wi‑Fi、手機熱點、USB、FTP，以及無卡拍攝、記憶卡備份和套用色調。'),
'en':dict(features='Features',cameras='Cameras',guides='Guides',compare='vs SnapBridge',contact='Contact',download='Download',home='Home',
 get='Get it on Google Play',more='Read more',free='All features are free until 28 February 2027.',steps='Steps',related='Related guides',
 conn='Connecting your camera',topics='Shooting and sorting photos',privacy='Privacy policy',manual='Full manual (Chinese)',
 foot='AeroCam is an independent app, not affiliated with or endorsed by Nikon. Nikon, NIKKOR and SnapBridge are trademarks of their owners.',
 guidesTitle='Guides',guidesLead='Follow along the first time you connect. Each step shows the camera’s screen, photographed on a Zf.',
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
 'bluetooth':('用藍牙配對 Nikon 相機','第一次用，先做這個。配對後會同步時間和位置，也會自動收到縮小的 JPEG。'),
 'camera-wifi':('一鍵連上相機的 Wi‑Fi','手機用藍牙叫醒相機的 Wi‑Fi，再自己連過去，不用每次進相機選單。'),
 'hotspot':('用手機熱點傳照片','在外面沒有 Wi‑Fi 時用。設定一次，之後相機開機就會自己連上手機。'),
 'same-wifi':('用家裡或工作室的 Wi‑Fi','手機和相機連同一台路由器，適合在室內長時間拍攝。'),
 'usb':('用 USB 線連接相機','步驟最少，適合傳影片和備份整張記憶卡。'),
 'ftp':('用相機內建的 FTP 傳送','相機自己把照片送到手機。適合相機的網路選單裡有 FTP 伺服器選項的機型。')},
'en':{
 'bluetooth':('Pair a Nikon camera over Bluetooth','Start here. Once paired, the camera gets the time and location from your phone, and small JPEGs arrive by themselves.'),
 'camera-wifi':('Join the camera’s Wi‑Fi with one tap','Your phone wakes the camera’s Wi‑Fi over Bluetooth and joins it, with no trip through the camera’s menus.'),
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
 ('note','D750、D7200 這類沒有藍牙的機型，請在相機選單打開 Wi‑Fi，手機直接連過去。')]),
'en':('Six ways to connect: which one?','Pick by what you’re doing. You don’t need to set up all six.',[
 ('table',['What you’re doing','Use','What you get'],[
  ['Just installed, want a quick try','Bluetooth','Small JPEGs, plus time and location sync'],
  ['Browsing the card and picking a few','One‑tap (camera Wi‑Fi)','Originals. Needs Bluetooth pairing first and a card in the camera'],
  ['Outdoors, receiving originals as you shoot','Phone hotspot','JPEG and RAW originals'],
  ['At home or in a studio','Same Wi‑Fi','JPEG and RAW originals'],
  ['Videos, or a full card backup','USB cable','Originals and videos'],
  ['Camera has FTP and should send by itself','FTP','Whatever the camera sends']]),
 ('h','A good order'),('ol',['Pair Bluetooth first.','Then set up one‑tap. It’s the easiest way to look at the card.','If you often receive originals while shooting, add the phone hotspot.']),
 ('note','Cameras without Bluetooth, such as the D750 and D7200: turn on Wi‑Fi in the camera’s menu and join it from the phone.')])}),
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
'zh-TW':('相機關機，也能看照片和下載','拍完把相機收進包包，再用手機慢慢挑照片，省相機的電。',[
 ('h','先在相機上打開這個設定'),('ol',['按 MENU，進入網路選單 → 連接至智慧型裝置。','把「關機時上載」打開。','在 AeroCam 設定好一鍵連線（相機 Wi‑Fi）。']),
 ('p','之後相機關機時，在首頁點 Wi‑Fi 連線，就能打開相機相簿看照片和下載。'),
 ('h','哪些相機可以'),('p','網路選單裡有「關機時上載」的較新機型，例如 Zf、Z8、Z6III。較舊的機型（例如 Z6、Z6II）沒有這個選項。'),
 ('h','要注意'),('ul',['只適用相機自己的 Wi‑Fi。','沒有打開這個設定，相機一關機 Wi‑Fi 就會斷。','關機時不能刪除照片，要先打開相機電源。'])]),
'en':('Browse and download with the camera off','Put the camera away and pick photos on your phone. It saves the camera’s battery.',[
 ('h','Turn this on in the camera first'),('ol',['Press MENU and open Network menu → Connect to smart device.','Turn on Upload while off.','Set up one‑tap (camera Wi‑Fi) in AeroCam.']),
 ('p','From then on, with the camera off, connect from Wi‑Fi on Home and open the camera’s gallery to browse and download.'),
 ('h','Which cameras'),('p','Newer models with Upload while off in the Network menu, such as the Zf, Z8 and Z6III. Older ones such as the Z6 and Z6II don’t have it.'),
 ('h','Good to know'),('ul',['It only works over the camera’s own Wi‑Fi.','With the option off, Wi‑Fi drops as soon as the camera is switched off.','You can’t delete photos while the camera is off. Switch it on first.'])])}),
('no-card',{
'zh-TW':('沒插記憶卡，也能拍','忘了帶卡時，照片可以直接存到手機。',[
 ('img','nocard-home.jpg','首頁顯示照片只存手機'),
 ('ol',['用 USB 線、手機熱點或同一個 Wi‑Fi 連上相機。','用 Wi‑Fi 時，相機的連線類型要選「相機控制」。','在相機選單允許沒插卡時釋放快門。','按快門，照片會直接傳到手機。']),
 ('p','把卡插回去，會自動改回存在卡上。有插卡時也想只存手機，到「[[nav_settings]] → [[set_cat_shoot]] → [[set_capture_destination]]」選「[[set_dest_phone_only]]」。'),
 ('h','要注意'),('ul',['手機上是唯一一份，重要的照片請盡快備份。','每張都要等傳到手機，連拍會變慢。','沒插卡不能錄影。','一鍵連線（相機 Wi‑Fi）不支援無卡拍攝。'])]),
'en':('Shoot with no memory card','Forgot your card? Photos can go straight to your phone.',[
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
 ('card','相機相簿','不用拔卡，直接在手機上看記憶卡。',['放大檢查對焦，再決定要不要下載','兩個卡槽都看得到','下載時可以切到其他分頁','較新的機型關機時也能看'],None,['camera-off','backup']),
 ('remote','遠端拍攝','手機就是相機的螢幕，也是遙控器。',['調快門、光圈、ISO、白平衡，點畫面對焦','峰值對焦、斑馬紋、直方圖、水平儀','B 門、間隔定時、包圍曝光、對焦位移','透過 Wi‑Fi 遠端拍攝，需要連接至電腦選單裡有「連線類型」的較新機型。其他機型請用 USB'],'remote.jpg',['panorama-and-shake','no-card']),
 ('color','色調和編輯','用自己的照片試色調，滿意再寫進相機。',['預覽 .np3，寫入自訂 C1–C9','曝光、對比、亮部、暗部、裁切'],'np3.jpg',['styles']),
 ('share','分享','朋友掃 QR Code 就能拿到照片。',['可以加密碼，30 分鐘後自動停止','多張會打包成 zip'],'qr.jpg',['share']),
 ('daily','日常使用','設定好之後，就不太需要管它。',['拍的照片自動加上位置','多台相機都能管，點相機名稱就能切換','首頁看得到電量、鏡頭和記憶卡空間','深色、星空等介面主題'],None,['bluetooth'])]),
'en':('What AeroCam can do','From pressing the shutter to a photo on your phone, adjusted and shared. Jump to what you need:',[
 ('receive','Transfer as you shoot','Press the shutter and the photo is on your phone. It works in the background, even with the screen off.',['Six ways to connect. Unfinished photos are picked up after a dropped connection','Skip a photo, pause and resume','Save just the full-size JPEG inside a RAW','Waits when the phone is full, and the photos stay on the camera'],'roll.jpg',['choose-connection','raw-or-jpeg']),
 ('card','Camera gallery','See the memory card on your phone without taking it out.',['Zoom in to check focus before you download','Both card slots','Switch tabs while photos download','Works with the camera off on newer models'],None,['camera-off','backup']),
 ('remote','Remote shooting','Your phone becomes the camera’s screen and its remote.',['Set shutter speed, aperture, ISO and white balance, and tap to focus','Focus peaking, zebras, histogram and level','Bulb, interval, bracketing and focus shift','Over Wi‑Fi it needs a newer camera with Connection type in its Connect to computer menu. For others, use USB'],'remote.jpg',['panorama-and-shake','no-card']),
 ('color','Color and editing','Try a style on your own photo, then put it in the camera.',['Preview .np3 files and write them to custom slots C1–C9','Exposure, contrast, highlights, shadows and crop'],'np3.jpg',['styles']),
 ('share','Sharing','Friends scan a QR code to get the photos.',['Optional code, and it stops by itself after 30 minutes','Several photos are packed into a zip'],'qr.jpg',['share']),
 ('daily','Every day','Once it’s set up, you can mostly forget about it.',['Photos get their location automatically','Keep several cameras and switch by tapping the name','Battery, lens and card space on Home','Dark, night-sky and other themes'],None,['bluetooth'])]),
}
COMPARE={
'zh-TW':('AeroCam 和 SnapBridge，怎麼選？','SnapBridge 是 Nikon 官方的免費 App。兩個可以都裝，這裡列出實際差別。',[
 ('table',['','SnapBridge','AeroCam'],[
  ['邊拍邊傳','自動下載 JPEG 或 HEIF，尺寸約 200 萬像素；部分相機可以選 800 萬。不會自動下載 RAW 和影片。','用 Wi‑Fi 或 USB 自動接收原檔，JPEG 和 RAW 都可以。用藍牙時收縮小的 JPEG。'],
  ['挑照片下載','可以下載原檔。能不能下載 RAW 看機型。','可以下載 JPEG 和 RAW 原檔。'],
  ['遠端拍攝','可以調快門、光圈、ISO、白平衡，也能錄影。','除了這些設定，還有峰值對焦、斑馬紋、直方圖、包圍曝光和間隔定時。'],
  ['沒插記憶卡','官方說明沒有提到。','可以直接拍到手機。用相機自己的 Wi‑Fi 時不支援。'],
  ['更新相機韌體','支援的機型可以。','不行，請用 SnapBridge 或電腦。'],
  ['Nikon Imaging Cloud','可以連接。','不支援。'],
  ['手機','Android 和 iPhone','只有 Android 10 以上'],
  ['費用','免費','2027 年 2 月 28 日前全部免費']]),
 ('p',f'SnapBridge 的內容根據 Nikon 官方說明：<a href="{NIKON}downloading_pictures_as_they_are_taken_10.html">自動下載</a>、<a href="{NIKON}downloading_selected_pictures_12.html">選片下載</a>、<a href="{NIKON}remote_photography_with_live_view_17.html">遠端拍攝</a>、<a href="{NIKON}compatible_cameras_44.html">支援機型</a>。2027 年 1 月 2 日查閱，功能依機型和版本不同。'),
 ('h','SnapBridge 比較適合'),('ul',['你用 iPhone。','只要小張照片，用來傳訊息或發社群。','要更新相機韌體，或使用 Nikon Imaging Cloud。']),
 ('h','AeroCam 比較適合'),('ul',['想邊拍邊把原檔收到手機，包含 RAW。','想用手機當監看螢幕，或需要更多拍攝工具。','偶爾會忘記帶記憶卡。']),
 ('h','兩個都裝可以嗎？'),('p','可以。同一台相機一次只用一個 App 連線。從 SnapBridge 換過來時，請先在 SnapBridge 刪除相機，再到手機的藍牙設定取消配對。')]),
'en':('AeroCam or SnapBridge?','SnapBridge is Nikon’s own free app. You can have both, and here is how they differ.',[
 ('table',['','SnapBridge','AeroCam'],[
  ['Transfer as you shoot','Auto-downloads JPEG or HEIF at about 2 megapixels, or 8 on some cameras. RAW and video aren’t auto-downloaded.','Receives originals over Wi‑Fi or USB, both JPEG and RAW. Over Bluetooth you get small JPEGs.'],
  ['Pick and download','Originals are available. RAW depends on the camera.','JPEG and RAW originals.'],
  ['Remote shooting','Shutter speed, aperture, ISO and white balance, plus video recording.','Those settings plus focus peaking, zebras, histogram, bracketing and interval shooting.'],
  ['No memory card','Not mentioned in Nikon’s help pages.','Shoots straight to the phone, except over the camera’s own Wi‑Fi.'],
  ['Camera firmware updates','Yes, on supported cameras.','No. Use SnapBridge or a computer.'],
  ['Nikon Imaging Cloud','Yes.','No.'],
  ['Phones','Android and iPhone','Android 10 or later only'],
  ['Price','Free','Everything is free until 28 February 2027']]),
 ('p',f'SnapBridge details come from Nikon’s help pages: <a href="{NIKON}downloading_pictures_as_they_are_taken_10.html">auto download</a>, <a href="{NIKON}downloading_selected_pictures_12.html">selected downloads</a>, <a href="{NIKON}remote_photography_with_live_view_17.html">remote photography</a> and <a href="{NIKON}compatible_cameras_44.html">compatible cameras</a>. Checked on 2 January 2027. Features vary by camera and version.'),
 ('h','SnapBridge suits you better if'),('ul',['You use an iPhone.','You only want small photos for messages and social media.','You need firmware updates or Nikon Imaging Cloud.']),
 ('h','AeroCam suits you better if'),('ul',['You want originals on your phone as you shoot, RAW included.','You want your phone as a monitor, or more shooting tools.','You sometimes forget your memory card.']),
 ('h','Can I install both?'),('p','Yes. Connect a camera with one app at a time. When moving from SnapBridge, delete the camera there first, then unpair it in the phone’s Bluetooth settings.')]),
}
# Cameras: group, models, tested. Groups follow AeroCamCore CameraModels.
CAMS=[('newer','Z9 Z8 Z6III Zf Z70 Z50II Z5II ZR'),('earlier','Z6II Z7II Z6 Z7 Z5 Z50 Zfc Z30 D6 D780'),('btwifi','D850 D500 D7500 D5600'),('btonly','D3500 D3400'),('wifi','Df D750 D7200 D7100 D5500 D5300 D3300')]
TESTED=['Zf','D750']
NEXT=['Z70'] # not in the Store version's list yet
CAM_T={
'zh-TW':dict(title='你的相機能用嗎？',lead='選你的機型，看可以怎麼連線、先做哪一步。',search='輸入機型，例如 Zf',none='清單裡沒有這台。沒有無線功能的相機，可以試試 USB 線。',
 tested='已用實機測試',untested='還沒用實機驗證',how='連線方式',remote='遠端拍攝',start='先看這篇',
 next='目前的 0.1.7 版清單裡還沒有這台，下一版會加入。',
 honest='目前用 Zf 和 D750 實機測試過。其他機型是照選單和連線方式列出來的，還沒驗證。你有其他機型的話，試完請告訴我結果。',
 g={'newer':('新版選單的機型','藍牙、Wi‑Fi（一鍵連線、手機熱點、同一個 Wi‑Fi）、USB','Wi‑Fi 或 USB','bluetooth'),
  'earlier':('舊版選單的機型','藍牙、Wi‑Fi（一鍵連線、手機熱點、同一個 Wi‑Fi）、USB','USB','bluetooth'),
  'btwifi':('有藍牙和 Wi‑Fi 的單眼','先配對藍牙，再一鍵連線；也可以用 USB','依機型，請先試試看','bluetooth'),
  'btonly':('只有藍牙的單眼','藍牙；看記憶卡請用 USB','依機型，請先試試看','bluetooth'),
  'wifi':('只有 Wi‑Fi 的單眼','在相機選單打開 Wi‑Fi，手機直接連；也可以用 USB','依機型，請先試試看','choose-connection')},
 other='其他廠牌',otherT='Sony、Canon、富士等相機可以用 USB 線看照片、下載和備份。富士 X‑T50 和 Sony α6400 已經實測。自動傳輸和遠端拍攝只支援 Nikon。',
 check='連不上時，打開「[[nav_settings]]」裡的「[[camcheck_title]]」，把結果寄給我。',contactBtn='回報你的機型'),
'en':dict(title='Does it work with your camera?',lead='Pick your model to see how it connects and where to start.',search='Type a model, such as Zf',none='That one isn’t on the list. For cameras without wireless, try a USB cable.',
 tested='Tested on a real camera',untested='Not verified on a real camera yet',how='Connects by',remote='Remote shooting',start='Start with',
 next='It isn’t in the list in the current version, 0.1.7. The next version adds it.',
 honest='Tested on a real Zf and D750. The others are listed by their menus and connections and aren’t verified yet. If you have one, please tell me how it goes.',
 g={'newer':('Newer menus','Bluetooth, Wi‑Fi (one‑tap, phone hotspot, same Wi‑Fi) and USB','Wi‑Fi or USB','bluetooth'),
  'earlier':('Earlier menus','Bluetooth, Wi‑Fi (one‑tap, phone hotspot, same Wi‑Fi) and USB','USB','bluetooth'),
  'btwifi':('DSLRs with Bluetooth and Wi‑Fi','Pair Bluetooth, then one‑tap. USB works too','Depends on the model, so try it first','bluetooth'),
  'btonly':('DSLRs with Bluetooth only','Bluetooth. Use USB to browse the card','Depends on the model, so try it first','bluetooth'),
  'wifi':('DSLRs with Wi‑Fi only','Turn on Wi‑Fi in the camera’s menu and join it. USB works too','Depends on the model, so try it first','choose-connection')},
 other='Other brands',otherT='With Sony, Canon, Fujifilm and other cameras you can browse, download and back up photos over USB. The Fujifilm X‑T50 and Sony α6400 have been tested. Auto-transfer and remote shooting are Nikon only.',
 check='If it won’t connect, open [[camcheck_title]] in [[nav_settings]] and send me the result.',contactBtn='Report your camera'),
}
# The home page's extra sections
HOME_T={
'zh-TW':dict(guides='第一次用，從這裡開始',guidesSub='照著相機畫面一步一步做。',allGuides='看全部指南',allFeatures='看每個功能的說明',compare='已經在用 SnapBridge？',compareSub='兩個可以都裝。看看哪個比較適合你的拍法。',compareBtn='看比較',allCams='看全部機型',shot='AeroCam 的手機相簿'),
'en':dict(guides='New here? Start with these',guidesSub='Step by step, with the camera’s own screens.',allGuides='All guides',allFeatures='More about each feature',compare='Already using SnapBridge?',compareSub='You can have both. See which one fits how you shoot.',compareBtn='Compare',allCams='All cameras',shot='The photo gallery in AeroCam'),
}
