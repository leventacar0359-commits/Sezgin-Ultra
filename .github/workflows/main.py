#!/usr/bin/env python3
# ANDRO LEVO - AYAZ V18 OCEAN ULTRA
# Self-contained Python 3.9+ Android project generator.
# Keep this file in the GitHub repository root. No additional PDF or JSON is needed.
# Run: python3 main.py   (generate project and structural checks)
# Optional: python3 main.py --build  (requires Gradle 8.7, JDK17 and Android SDK 34)
# The 734 satellite records were compared against all 15 pages of the supplied PDF.
from pathlib import Path
import argparse, base64, gzip, json, shutil, subprocess, xml.etree.ElementTree as ET
def put(path, content):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
def generate():
    put('app/build.gradle.kts', r'''plugins { id("com.android.application"); id("org.jetbrains.kotlin.android") }
android {
  namespace = "com.androleve.auto"
  compileSdk = 34
  defaultConfig { applicationId = "com.androleve.auto"; minSdk = 26; targetSdk = 34; versionCode = 180; versionName = "18 AYAZ Ocean Ultra" }
  compileOptions { sourceCompatibility = JavaVersion.VERSION_17; targetCompatibility = JavaVersion.VERSION_17 }
  kotlinOptions { jvmTarget = "17" }
}
dependencies {
  implementation("androidx.media:media:1.7.0")
  implementation("com.github.bumptech.glide:glide:4.16.0")
  implementation("androidx.media3:media3-exoplayer:1.4.1")
  implementation("androidx.media3:media3-exoplayer-hls:1.4.1")
  implementation("androidx.media3:media3-exoplayer-dash:1.4.1")
  implementation("androidx.media3:media3-ui:1.4.1")
  implementation("androidx.media3:media3-exoplayer-rtsp:1.4.1")
  testImplementation("junit:junit:4.13.2")
  testImplementation("org.json:json:20240303")
}''')
    put('app/src/main/AndroidManifest.xml', r'''<manifest xmlns:android="http://schemas.android.com/apk/res/android">
<uses-permission android:name="android.permission.INTERNET"/><uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS"/><uses-permission android:name="android.permission.FOREGROUND_SERVICE"/><uses-permission android:name="android.permission.FOREGROUND_SERVICE_MEDIA_PLAYBACK"/><uses-permission android:name="android.permission.ACCESS_FINE_LOCATION"/><uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION"/>
<queries><package android:name="com.google.android.youtube"/><package android:name="com.google.android.apps.youtube.music"/><package android:name="com.google.android.apps.maps"/></queries>
<application android:label="ANDRO LEVO AYAZ" android:allowBackup="true" android:fullBackupContent="@xml/ayaz_backup_rules" android:dataExtractionRules="@xml/ayaz_data_extraction_rules" android:usesCleartextTraffic="false" android:theme="@android:style/Theme.Material.NoActionBar" android:icon="@mipmap/ic_launcher" android:roundIcon="@mipmap/ic_launcher">
<meta-data android:name="com.google.android.gms.car.application" android:resource="@xml/automotive_app_desc"/>
<activity android:name=".MainActivity" android:configChanges="orientation|screenSize|screenLayout|keyboardHidden" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter><intent-filter><action android:name="android.media.action.MEDIA_PLAY_FROM_SEARCH"/><category android:name="android.intent.category.DEFAULT"/></intent-filter></activity>
<activity android:name=".VideoPlayerActivity" android:exported="false"/>
<activity android:name=".WebMediaActivity" android:exported="false"/>
<service android:name=".AndroLevoMediaService" android:exported="true" android:foregroundServiceType="mediaPlayback"><intent-filter><action android:name="android.media.browse.MediaBrowserService"/></intent-filter></service>
</application></manifest>''')
    # Complete 734-record satellite catalog, losslessly compressed.
    put('app/src/main/assets/turksat.json', gzip.decompress(base64.b64decode(
        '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'
        '8f8AYw8f1X4YBAA='
    )).decode("utf-8"))
    put('app/src/main/java/com/androleve/auto/AndroLevoMediaService.kt', r'''package com.androleve.auto
import android.app.*
import android.content.Intent
import android.os.Bundle
import android.net.Uri
import android.support.v4.media.*
import android.support.v4.media.session.*
import androidx.media.MediaBrowserServiceCompat
import androidx.media3.common.*
import androidx.media3.exoplayer.ExoPlayer
class AndroLevoMediaService:MediaBrowserServiceCompat(){
 private lateinit var session:MediaSessionCompat
 private lateinit var player:ExoPlayer
 private val fallback=Channel("FIP Radyo","https://icecast.radiofrance.fr/fip-hifi.aac","Radyo")
 private var channels=listOf(fallback)
 private var current=0
 private var loading=false
 private val waiting=mutableListOf<Result<MutableList<MediaBrowserCompat.MediaItem>>>()
 private val main=android.os.Handler(android.os.Looper.getMainLooper())
 private var closed=false
 private fun normalized(c:Channel)=java.text.Normalizer.normalize(c.title.trim().lowercase(java.util.Locale("tr","TR")),java.text.Normalizer.Form.NFKC).replace(Regex("[ ]+")," ")
 private fun id(c:Channel)=java.util.UUID.nameUUIDFromBytes(c.url.toByteArray()).toString()
 private fun items()=channels.map{c->MediaBrowserCompat.MediaItem(MediaDescriptionCompat.Builder().setMediaId(id(c)).setTitle(c.title).setSubtitle("Canli radyo").apply{if(c.logo.startsWith("https://"))setIconUri(Uri.parse(c.logo))}.build(),MediaBrowserCompat.MediaItem.FLAG_PLAYABLE)}.toMutableList()
 private fun refresh(done:()->Unit){
  if(loading){main.postDelayed({if(!closed)refresh(done)},300);return}
  loading=true
  Thread{
   val cache=getSharedPreferences("catalog",0)
   val old=cache.getString("radio","").orEmpty()
   val raw=if(old.isNotBlank()&&System.currentTimeMillis()-cache.getLong("radio_time",0)<86400000L)old else runCatching{java.net.URL("https://de1.api.radio-browser.info/json/stations/bycountrycodeexact/TR?hidebroken=true&limit=1000").openConnection().apply{connectTimeout=8000;readTimeout=10000}.getInputStream().bufferedReader().use{it.readText()}.also{org.json.JSONArray(it);cache.edit().putString("radio",it).putLong("radio_time",System.currentTimeMillis()).apply()}}.getOrDefault(old)
   val list=runCatching{val arr=org.json.JSONArray(raw);(0 until arr.length()).map{val o=arr.getJSONObject(it);Channel(o.optString("name"),o.optString("url_resolved"),"Radyo",o.optString("favicon"))}}.getOrDefault(emptyList())+M3uParser.parse(cache.getString("custom_radio","").orEmpty())+fallback
   val usage=getSharedPreferences("channel_usage",0)
   val sorted=list.filter{it.url.startsWith("https://")&&it.title.isNotBlank()}.distinctBy{it.url}.sortedWith(compareByDescending<Channel>{usage.getLong(it.url,0)}.thenByDescending{it.logo.startsWith("https://")}.thenBy{it.title}).distinctBy{normalized(it)}.take(500)
   main.post{if(!closed){val previous=channels.getOrNull(current)?.url;channels=sorted;current=channels.indexOfFirst{it.url==previous}.coerceAtLeast(0);loading=false;done()}}
  }.start()
 }
 override fun onCreate(){super.onCreate();player=ExoPlayer.Builder(this).build();player.setAudioAttributes(AudioAttributes.Builder().setUsage(C.USAGE_MEDIA).setContentType(C.AUDIO_CONTENT_TYPE_MUSIC).build(),true);player.setHandleAudioBecomingNoisy(true)
 session=MediaSessionCompat(this,"AndroLevo");session.setSessionActivity(PendingIntent.getActivity(this,0,Intent(this,MainActivity::class.java),PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT));session.setCallback(object:MediaSessionCompat.Callback(){
 override fun onPlay(){if(player.mediaItemCount==0)play(current)else{foreground();player.play()}}
 override fun onPause(){player.pause()}
 override fun onStop(){player.stop();stopForeground(STOP_FOREGROUND_REMOVE);stopSelf()}
 override fun onSkipToNext(){play((current+1)%channels.size)}
 override fun onSkipToPrevious(){play((current+channels.size-1)%channels.size)}
 override fun onPlayFromMediaId(mediaId:String?,extras:Bundle?){val n=channels.indexOfFirst{id(it)==mediaId};if(n>=0)play(n)}
 override fun onPlayFromSearch(query:String?,extras:Bundle?){refresh{val n=if(query.isNullOrBlank())0 else channels.indexOfFirst{it.title.contains(query,true)};if(n>=0)play(n)else session.setPlaybackState(PlaybackStateCompat.Builder().setState(PlaybackStateCompat.STATE_ERROR,0,0f).setErrorMessage("Radyo bulunamadi").build())}}
 });session.isActive=true;sessionToken=session.sessionToken
 player.addListener(object:Player.Listener{override fun onEvents(p:Player,events:Player.Events){state()}});state()
 }
 private fun state(){val status=when{player.playerError!=null->PlaybackStateCompat.STATE_ERROR;player.playbackState==Player.STATE_BUFFERING->PlaybackStateCompat.STATE_BUFFERING;player.isPlaying->PlaybackStateCompat.STATE_PLAYING;player.playbackState==Player.STATE_IDLE->PlaybackStateCompat.STATE_STOPPED;else->PlaybackStateCompat.STATE_PAUSED};session.setPlaybackState(PlaybackStateCompat.Builder().setActions(PlaybackStateCompat.ACTION_PLAY or PlaybackStateCompat.ACTION_PAUSE or PlaybackStateCompat.ACTION_PLAY_PAUSE or PlaybackStateCompat.ACTION_STOP or PlaybackStateCompat.ACTION_SKIP_TO_NEXT or PlaybackStateCompat.ACTION_SKIP_TO_PREVIOUS or PlaybackStateCompat.ACTION_PLAY_FROM_MEDIA_ID or PlaybackStateCompat.ACTION_PLAY_FROM_SEARCH).setState(status,0,if(player.isPlaying)1f else 0f).build())}
 private fun foreground(){val nm=getSystemService(NotificationManager::class.java);nm.createNotificationChannel(NotificationChannel("media","Medya",NotificationManager.IMPORTANCE_LOW));startForeground(1,Notification.Builder(this,"media").setSmallIcon(android.R.drawable.ic_media_play).setContentTitle(channels[current].title).setContentIntent(session.controller.sessionActivity).setOngoing(true).build())}
 private fun play(n:Int){current=n;val c=channels[n];foreground();session.setMetadata(MediaMetadataCompat.Builder().putString(MediaMetadataCompat.METADATA_KEY_MEDIA_ID,id(c)).putString(MediaMetadataCompat.METADATA_KEY_TITLE,c.title).putString(MediaMetadataCompat.METADATA_KEY_ART_URI,c.logo).build());player.setMediaItem(MediaItem.fromUri(c.url));player.trackSelectionParameters=player.trackSelectionParameters.buildUpon().setTrackTypeDisabled(C.TRACK_TYPE_VIDEO,true).build();player.prepare();player.play();val u=getSharedPreferences("channel_usage",0);u.edit().putLong(c.url,u.getLong(c.url,0)+1).apply()}
 override fun onGetRoot(p:String,u:Int,h:Bundle?):BrowserRoot?{if(packageManager.getPackagesForUid(u)?.contains(p)!=true)return null;return BrowserRoot("root",null)}
 override fun onLoadChildren(id:String,r:Result<MutableList<MediaBrowserCompat.MediaItem>>){if(id!="root"){r.sendResult(mutableListOf());return};r.detach();refresh{r.sendResult(items())}}
 override fun onDestroy(){closed=true;main.removeCallbacksAndMessages(null);player.release();session.release();super.onDestroy()}
}
''')
    put('app/src/main/java/com/androleve/auto/AyazCatalog.kt', r'''package com.androleve.auto

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject
import java.text.Collator
import java.text.Normalizer
import java.util.Locale
import java.security.MessageDigest

object AyazIdentity {
    val locale = Locale("tr","TR")
    private val quality = Regex("(?i)\\s+(HD|SD|FHD|UHD|4K|FULL\\s*HD)$")
    fun name(raw:String):String = raw.trim().trimEnd('.').trim().replace(quality,"").trim()
    fun folded(raw:String):String = Normalizer.normalize(raw.replace('ı','i').replace('İ','I').uppercase(Locale.ROOT), Normalizer.Form.NFD).replace(Regex("\\p{M}+"),"")
    fun id(raw:String,radio:Boolean=false):String = (if (radio) "rd:" else "tv:")+folded(name(raw)).replace(Regex("\\s+"),"")
    fun sorted(entries:List<AyazEntry>):List<AyazEntry> {
        val c=Collator.getInstance(locale)
        return entries.sortedWith(Comparator { a,b -> val n=c.compare(a.title,b.title); if(n!=0)n else a.id.compareTo(b.id) })
    }
    fun order(ids:List<String>, current:List<String>):List<String> = (ids+current).distinct()
    fun move(ids:List<String>, from:String, target:Int):List<String> {
        val list=ids.toMutableList()
        if(!list.remove(from))return ids
        list.add(target.coerceIn(0,list.size),from)
        return list
    }
    fun sourceAllowed(raw:String):Boolean = runCatching {
        val u=java.net.URI(raw)
        u.host!=null && u.userInfo==null && raw.length<=8192 && when(u.scheme?.lowercase(Locale.ROOT)){
            "https" -> true
            "rtsp" -> true // user-selected authorized receiver, Media3 RTSP supported formats only
            else -> false
        }
    }.getOrDefault(false)
}

data class AyazEntry(val id:String,val title:String,val radio:Boolean,val records:List<JSONObject>,val sources:List<Channel>){
    val logo:String get()=sources.firstOrNull{it.logo.startsWith("https://")}?.logo.orEmpty()
    val urls:List<String> get()=sources.flatMap{listOf(it.url)+it.alternatives}.filter(AyazIdentity::sourceAllowed).distinct()
    val category:String get()=if(radio)"Radyo" else sources.firstOrNull()?.group?:"Uydu"
    val status:String get()=when{
        urls.isNotEmpty()->"Kaynak mevcut · oynatınca doğrulanır"
        records.isNotEmpty() && records.all{!it.isNull("encryption") && it.optString("encryption")!="Şifresiz"}->"Yetkili abonelik / alıcı gerekli"
        records.isNotEmpty()->"Uydu alıcısı veya internet kaynağı gerekli"
        else->"Kaynak yok"
    }
    fun asChannel()=Channel(title,urls.first(),category,logo,urls.drop(1))
}
object AyazCatalog {
    fun merge(records:List<JSONObject>,sources:List<Channel>,custom:Map<String,String>):List<AyazEntry>{
        val satellite=records.groupBy{AyazIdentity.id(it.getString("name"),it.optString("format")=="RD")}
        val internet=sources.filter{it.title.isNotBlank()&&AyazIdentity.sourceAllowed(it.url)}.groupBy{AyazIdentity.id(it.title,it.group.equals("Radyo",true))}
        val ids=(satellite.keys+internet.keys).distinct()
        return AyazIdentity.sorted(ids.map { id ->
            val rows=satellite[id].orEmpty()
            val streams=internet[id].orEmpty()
            val radio=id.startsWith("rd:")
            val title=AyazIdentity.name(rows.firstOrNull()?.getString("name")?:streams.first().title)
            val manual=custom[id]?.takeIf(AyazIdentity::sourceAllowed)?.let{listOf(Channel(title,it,if(radio)"Radyo" else "Uydu alıcısı"))}.orEmpty()
            AyazEntry(id,title,radio,rows,manual+streams)
        })
    }
}
data class AyazLineup(val order:List<String> = emptyList(),val favorites:Set<String> = emptySet(),val hidden:Set<String> = emptySet(),val custom:Boolean=false){
    fun ordered(entries:List<AyazEntry>):List<AyazEntry>{
        val alpha=AyazIdentity.sorted(entries)
        if(!custom)return alpha
        val map=alpha.associateBy{it.id}
        return AyazIdentity.order(order,alpha.map{it.id}).mapNotNull{map[it]}
    }
    fun json()=JSONObject().put("version",1).put("custom",custom).put("order",JSONArray(order)).put("favorites",JSONArray(favorites.sorted())).put("hidden",JSONArray(hidden.sorted()))
    companion object{
        fun parse(o:JSONObject):AyazLineup{
            require(o.getInt("version")==1)
            fun arr(key:String):List<String>{
                val a=o.getJSONArray(key); require(a.length()<=20000)
                return (0 until a.length()).map{ a.getString(it).also{v->require(v.length in 4..256 && (v.startsWith("tv:")||v.startsWith("rd:"))) } }.distinct()
            }
            return AyazLineup(arr("order"),arr("favorites").toSet(),arr("hidden").toSet(),o.getBoolean("custom"))
        }
    }
}

class AyazStore(context:Context){
    private val p=context.getSharedPreferences("ayaz_lineup",Context.MODE_PRIVATE)
    private val privateSources=context.getSharedPreferences("ayaz_sources",Context.MODE_PRIVATE)
    fun load():AyazLineup=runCatching{AyazLineup.parse(JSONObject(p.getString("state","").orEmpty()))}.getOrDefault(AyazLineup())
    fun hasProfile()=p.contains("state")
    fun save(s:AyazLineup):Boolean=p.edit().putString("state",s.json().toString()).commit()
    fun sources():Map<String,String> = privateSources.all.mapNotNull{(k,v)->(v as? String)?.let{k to it}}.toMap()
    fun source(id:String,url:String):Boolean=if(url.isBlank())privateSources.edit().remove(id).commit() else AyazIdentity.sourceAllowed(url)&&privateSources.edit().putString(id,url).commit()
    companion object{
        private fun digest(body:String):String=MessageDigest.getInstance("SHA-256").digest(body.toByteArray(Charsets.UTF_8)).joinToString(""){"%02x".format(it.toInt() and 255)}
        fun export(s:AyazLineup):String { val body=s.json().toString();return JSONObject().put("format","ANDRO_LEVO_AYAZ").put("sha256",digest(body)).put("payload",body).toString(2) }
        fun restore(text:String):AyazLineup { require(text.length<=2_000_000);val o=JSONObject(text);require(o.getString("format")=="ANDRO_LEVO_AYAZ");val b=o.getString("payload");require(o.getString("sha256")==digest(b));return AyazLineup.parse(JSONObject(b)) }
    }
}
''')
    put('app/src/main/java/com/androleve/auto/AyazIcons.kt', r'''package com.androleve.auto

import android.content.Context
import android.graphics.*
import android.graphics.drawable.GradientDrawable
import android.view.View
import android.view.Gravity
import android.widget.*
import kotlin.math.*

/** Original, consistent vector symbols on a 24x24 design grid. */
class AyazIcon(context:Context, private val name:String, private val tone:Int):View(context){
    private val paint=Paint(Paint.ANTI_ALIAS_FLAG).apply{color=tone;strokeWidth=1.9f;strokeCap=Paint.Cap.ROUND;strokeJoin=Paint.Join.ROUND;style=Paint.Style.STROKE}
    override fun onDraw(c:Canvas){
        super.onDraw(c);val side=min(width,height)*0.52f;val s=side/24f;c.save();c.translate((width-side)/2,(height-side)/2);c.scale(s,s)
        fun line(a:Float,b:Float,d:Float,e:Float)=c.drawLine(a,b,d,e,paint)
        fun path(vararg p:Float){val q=Path();q.moveTo(p[0],p[1]);for(i in 2 until p.size step 2)q.lineTo(p[i],p[i+1]);c.drawPath(q,paint)}
        fun circle(x:Float,y:Float,r:Float)=c.drawCircle(x,y,r,paint)
        when(name){
          "home"->{path(3f,10f,12f,3f,21f,10f);path(5f,10f,5f,21f,10f,21f,10f,15f,14f,15f,14f,21f,19f,21f,19f,10f)}
          "back"->{path(11f,5f,4f,12f,11f,19f);line(4f,12f,21f,12f)}
          "forward"->{path(13f,5f,20f,12f,13f,19f);line(3f,12f,20f,12f)}
          "previous"->{line(4f,5f,4f,19f);path(19f,5f,7f,12f,19f,19f,19f,5f)}
          "next"->{line(20f,5f,20f,19f);path(5f,5f,17f,12f,5f,19f,5f,5f)}
          "list"->{for(y in listOf(5f,12f,19f)){circle(4f,y,0.8f);line(8f,y,21f,y)}}
          "full"->{path(4f,9f,4f,4f,9f,4f);path(15f,4f,20f,4f,20f,9f);path(20f,15f,20f,20f,15f,20f);path(9f,20f,4f,20f,4f,15f)}
          "restore"->{path(9f,4f,9f,9f,4f,9f);path(15f,4f,15f,9f,20f,9f);path(20f,15f,15f,15f,15f,20f);path(4f,15f,9f,15f,9f,20f)}
          "star","star_on"->{val q=Path();for(i in 0..9){val a=-Math.PI/2+i*Math.PI/5;val r=if(i%2==0)10 else 4.8;val x=(12+cos(a)*r).toFloat();val y=(12+sin(a)*r).toFloat();if(i==0)q.moveTo(x,y)else q.lineTo(x,y)};q.close();if(name=="star_on")paint.style=Paint.Style.FILL;c.drawPath(q,paint);paint.style=Paint.Style.STROKE}
          "refresh"->{c.drawArc(4f,4f,20f,20f,-45f,285f,false,paint);path(20f,3f,20f,9f,14f,9f)}
          "search"->{circle(10f,10f,6f);line(15f,15f,21f,21f)}
          "plus"->{line(12f,4f,12f,20f);line(4f,12f,20f,12f)}
          "play"->{path(7f,4f,21f,12f,7f,20f,7f,4f)}
          "pause"->{line(8f,5f,8f,19f);line(16f,5f,16f,19f)}
          "sort"->{path(3f,8f,7f,4f,11f,8f);line(7f,4f,7f,20f);path(13f,16f,17f,20f,21f,16f);line(17f,4f,17f,20f)}
          "up"->{path(5f,13f,12f,6f,19f,13f);line(12f,6f,12f,21f)}
          "down"->{path(5f,11f,12f,18f,19f,11f);line(12f,3f,12f,18f)}
          "filter"->{path(3f,4f,21f,4f,15f,12f,15f,19f,9f,21f,9f,12f,3f,4f)}
          "backup"->{path(4f,15f,4f,21f,20f,21f,20f,15f);path(7f,9f,12f,4f,17f,9f);line(12f,4f,12f,16f)}
          "mic"->{c.drawRoundRect(9f,3f,15f,15f,3f,3f,paint);c.drawArc(6f,7f,18f,19f,0f,180f,false,paint);line(12f,19f,12f,22f)}
          "satellite"->{c.drawArc(3f,3f,19f,19f,0f,90f,false,paint);line(5f,19f,19f,5f);circle(19f,5f,1.5f);line(12f,18f,12f,22f);line(6f,22f,18f,22f)}
          "volume","mute"->{path(3f,9f,7f,9f,12f,5f,12f,19f,7f,15f,3f,15f,3f,9f);if(name=="mute"){line(16f,9f,21f,15f);line(21f,9f,16f,15f)}else{c.drawArc(10f,7f,20f,17f,-60f,120f,false,paint);c.drawArc(8f,3f,24f,21f,-55f,110f,false,paint)}}
          "warning"->{path(12f,3f,22f,21f,2f,21f,12f,3f);line(12f,9f,12f,14f);circle(12f,17f,.75f)}
          "close"->{line(5f,5f,19f,19f);line(19f,5f,5f,19f)}
          "edit"->{path(4f,16f,16f,4f,20f,8f,8f,20f,4f,20f,4f,16f)}
          "eye"->{path(2f,12f,7f,7f,12f,5f,17f,7f,22f,12f,17f,17f,12f,19f,7f,17f,2f,12f);circle(12f,12f,3f)}
          else->{circle(12f,12f,9f);line(12f,11f,12f,18f);circle(12f,6f,0.8f)}
        };c.restore()
    }
}
''')
    put('app/src/main/java/com/androleve/auto/M3uParser.kt', r'''package com.androleve.auto
data class Channel(val title:String,val url:String,val group:String="Diğer",val logo:String="",val alternatives:List<String> = emptyList())
object M3uParser {
  fun parse(text:String):List<Channel> {
    var title=""; var group="Diğer"; var logo=""
    return text.lineSequence().map { it.trim() }.mapNotNull { line ->
      when { line.startsWith("#EXTINF") -> { title=line.substringAfterLast(','); logo=line.substringAfter("tvg-logo=", "").substringAfter('"', "").substringBefore('"'); group=line.substringAfter("group-title=", "").substringAfter('"', "").substringBefore('"').ifBlank{"Diğer"}; null }
      line.startsWith("https://") || line.startsWith("http://") || line.startsWith("rtsp://") -> Channel(title.ifBlank { line },line,group,logo).also { title="";group="Diğer";logo="" }
      else -> null }
    }.toList()
  }
}''')
    put('app/src/main/java/com/androleve/auto/MainActivity.kt', r'''package com.androleve.auto
import android.app.*
import android.os.*
import android.content.*
import android.net.Uri
import android.graphics.Color
import android.graphics.drawable.GradientDrawable
import android.widget.*
import android.view.*
import android.speech.RecognizerIntent
import android.location.LocationManager
class MainActivity:Activity(){
  private val prefs by lazy { getSharedPreferences("cockpit",0) }
  private val gold get() = prefs.getInt("accent",0xffffbf55.toInt())
  private val handler=Handler(Looper.getMainLooper())
  private fun open(url:String){ try { startActivity(Intent(Intent.ACTION_VIEW,Uri.parse(url))) } catch(e:Exception){ toast("Uygulama bulunamadı") } }
  private fun toast(s:String)=Toast.makeText(this,s,Toast.LENGTH_LONG).show()
  private fun web(url:String)=showWeb(url)
  private fun video(url:String)=showPlayer(listOf(url),0)
  private fun ask(title:String,initial:String="",done:(String)->Unit){ val e=EditText(this); e.setText(initial); AlertDialog.Builder(this).setTitle(title).setView(e).setPositiveButton("Tamam"){_,_->done(e.text.toString())}.setNegativeButton("İptal",null).show() }
  private fun nav(key:String){ val address=prefs.getString(key,"").orEmpty(); if(address.isBlank()) ask(key){prefs.edit().putString(key,it).apply(); nav(key)} else open("geo:0,0?q="+Uri.encode(address)) }
  private fun search(s:String)=open("geo:0,0?q="+Uri.encode(s))
  private fun voice(){try{startActivityForResult(Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,RecognizerIntent.LANGUAGE_MODEL_FREE_FORM).putExtra(RecognizerIntent.EXTRA_LANGUAGE,"tr-TR"),12)}catch(e:Exception){toast("Ses tanıma kullanılamıyor")}}
  private fun park(){ if(checkSelfPermission(android.Manifest.permission.ACCESS_FINE_LOCATION)!=android.content.pm.PackageManager.PERMISSION_GRANTED){requestPermissions(arrayOf(android.Manifest.permission.ACCESS_FINE_LOCATION,android.Manifest.permission.ACCESS_COARSE_LOCATION),9);return}; val lm=getSystemService(LocationManager::class.java); val loc=lm.getProviders(true).mapNotNull{runCatching{lm.getLastKnownLocation(it)}.getOrNull()}.maxByOrNull{it.time}; if(loc==null){toast("Konum bulunamadı");return}; prefs.edit().putString("park","${loc.latitude},${loc.longitude}").putLong("parkTime",System.currentTimeMillis()).apply();toast("Son bilinen konum kaydedildi") }
  private fun parking(){AlertDialog.Builder(this).setTitle("Arabam nerede?").setItems(arrayOf("Park konumunu kaydet","Kayıtlı konumu aç")){_,i->if(i==0)park() else {val p=prefs.getString("park",null);if(p==null)toast("Kayıt yok") else open("geo:$p?q=$p")}}.show()}
  private fun passengerDisplay(){
    val dm=getSystemService(android.hardware.display.DisplayManager::class.java)
    val displays=dm.getDisplays(android.hardware.display.DisplayManager.DISPLAY_CATEGORY_PRESENTATION)
    val choices=arrayOf("Bu yolcu cihazında tam ekran","Android ekran aktarım ayarları")+displays.map{"Bağımsız ekran: "+it.name}.toTypedArray()
    AlertDialog.Builder(this).setTitle("Yolcu ekranı - sürücünün görüş alanı dışında").setItems(choices){_,i->
      when(i){0->{window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);toast("Yolcu cihazı hazır; TV veya video seçin")};1->{runCatching{startActivity(Intent(android.provider.Settings.ACTION_CAST_SETTINGS))}.onFailure{toast("Ekran aktarımı desteklenmiyor")}};else->{val d=displays[i-2];runCatching{val opts=ActivityOptions.makeBasic().setLaunchDisplayId(d.displayId);startActivity(Intent(this,MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_MULTIPLE_TASK),opts.toBundle())}.onFailure{toast("Bu ekran uygulama başlatmayı desteklemiyor")}}}
    }.show()
  }
  private fun radio(){showCatalog(true)}
  private fun tv(){showCatalog(false)}
  private fun local(){startActivityForResult(Intent(Intent.ACTION_OPEN_DOCUMENT).setType("*/*").putExtra(Intent.EXTRA_MIME_TYPES,arrayOf("audio/*","video/*")).addCategory(Intent.CATEGORY_OPENABLE),11)}
  override fun onActivityResult(r:Int,c:Int,d:Intent?){super.onActivityResult(r,c,d);if(handleAyazResult(r,c,d))return;if(c!=RESULT_OK)return;if(r==14){val q=d?.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)?.firstOrNull();if(!q.isNullOrBlank())browser?.loadUrl("https://m.youtube.com/results?search_query="+Uri.encode(q));return};if(r==11)d?.data?.let{video(it.toString())};if(r==12){val s=d?.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)?.firstOrNull()?.lowercase(java.util.Locale("tr" )).orEmpty();when{ "youtube" in s->web("https://www.youtube.com");"radyo" in s->radio();"eve" in s->nav("Ev");"yakıt" in s->search("akaryakıt");"kaydet" in s->park();else->toast("Komut tanınmadı")}}}
  private fun settings(){
    val choices=arrayOf("Kokpit teması", "Kanal hafızası ve yedek", if(alwaysNav)"Gezinme: her zaman açık (kapat)" else "Gezinme: 2 sn / 0,5 sn (her zaman açık yap)")
    AlertDialog.Builder(this).setTitle("AYAZ ayarları").setItems(choices){_,i->when(i){
      0->{val names=arrayOf("Black Gold","Midnight Blue","Emerald","Carbon Red","Titanium","Violet");val tones=intArrayOf(0xffffbf55.toInt(),0xff65baff.toInt(),0xff55d6a0.toInt(),0xffff6464.toInt(),0xffd5dce5.toInt(),0xffb69aff.toInt());AlertDialog.Builder(this).setTitle("Kokpit teması").setItems(names){_,n->prefs.edit().putInt("accent",tones[n]).apply();recreate()}.show()}
      1->backupMenu()
      2->{prefs.edit().putBoolean("nav_always",!alwaysNav).apply();toast("Gezinme tercihi kaydedildi")}
    }}.setNegativeButton("Kapat",null).show()
  }
  private fun animateTap(v:View,action:()->Unit){if(!android.animation.ValueAnimator.areAnimatorsEnabled()){action();return};v.animate().scaleX(.96f).scaleY(.96f).setDuration(90).withEndAction{v.animate().scaleX(1f).scaleY(1f).setDuration(130).start();action()}.start()}
  override fun startActivity(intent:Intent?){super.startActivity(intent);if(android.os.Build.VERSION.SDK_INT<26 || android.animation.ValueAnimator.areAnimatorsEnabled())overridePendingTransition(android.R.anim.fade_in,android.R.anim.fade_out)}
  private fun dp(n:Int)=(n*resources.displayMetrics.density).toInt()
  private fun bg(a:Int,b:Int,r:Int=16,stroke:Int=0xff383b40.toInt())=GradientDrawable(GradientDrawable.Orientation.TL_BR,intArrayOf(a,b)).apply{cornerRadius=dp(r).toFloat();setStroke(dp(1),stroke)}
  private fun label(s:String,size:Float,color:Int=Color.WHITE,bold:Boolean=false)=TextView(this).apply{text=s;textSize=size;setTextColor(color);if(bold)setTypeface(null,android.graphics.Typeface.BOLD);maxLines=1;ellipsize=android.text.TextUtils.TruncateAt.END}
  private fun symbol(id:Int,tint:Int)=object:View(this){
    val p=android.graphics.Paint(3).apply{color=tint;strokeWidth=2.1f;strokeCap=android.graphics.Paint.Cap.ROUND;strokeJoin=android.graphics.Paint.Join.ROUND}
    override fun onDraw(c:android.graphics.Canvas){super.onDraw(c);val scale=minOf(width,height)/32f;c.save();c.translate((width-32*scale)/2,(height-32*scale)/2);c.scale(scale,scale);p.style=android.graphics.Paint.Style.STROKE
      fun line(x:Float,y:Float,u:Float,v:Float)=c.drawLine(x,y,u,v,p)
      fun rect(x:Float,y:Float,u:Float,v:Float)=c.drawRoundRect(x,y,u,v,2f,2f,p)
      fun path(vararg xy:Float){val q=android.graphics.Path();q.moveTo(xy[0],xy[1]);for(i in 2 until xy.size step 2)q.lineTo(xy[i],xy[i+1]);c.drawPath(q,p)}
      when(id){
        0->{rect(4f,6f,28f,23f);line(16f,23f,16f,27f);line(10f,27f,22f,27f)}
        1->{rect(3f,7f,29f,25f);p.style=android.graphics.Paint.Style.FILL;path(13f,11f,23f,16f,13f,21f,13f,11f)}
        2->{line(18f,5f,18f,23f);line(18f,5f,26f,8f);p.style=android.graphics.Paint.Style.FILL;c.drawOval(8f,19f,19f,28f,p)}
        3->{rect(9f,3f,23f,29f);line(12f,9f,20f,9f);line(12f,14f,20f,14f);line(14f,25f,18f,25f)}
        4->{rect(5f,5f,28f,23f);c.drawArc(-7f,16f,15f,38f,270f,90f,false,p);c.drawArc(-3f,21f,8f,32f,270f,90f,false,p)}
        5->{rect(4f,11f,28f,26f);line(6f,11f,24f,4f);c.drawCircle(11f,18f,4f,p);line(19f,16f,25f,16f);line(19f,21f,25f,21f)}
        6->{rect(8f,4f,28f,24f);path(4f,10f,4f,28f,22f,28f);path(15f,9f,23f,14f,15f,19f,15f,9f)}
        7->{c.drawCircle(16f,16f,12f,p);c.drawOval(10f,4f,22f,28f,p);line(4f,16f,28f,16f);line(7f,10f,25f,10f);line(7f,22f,25f,22f)}
        8->{path(16f,3f,29f,16f,16f,29f,3f,16f,16f,3f);path(11f,21f,11f,13f,22f,13f,18f,9f);line(22f,13f,18f,17f)}
        9->{path(5f,15f,8f,7f,24f,7f,27f,15f);rect(4f,15f,28f,25f);line(7f,25f,7f,28f);line(25f,25f,25f,28f);line(8f,19f,12f,19f);line(20f,19f,24f,19f)}
        10->{path(3f,15f,16f,4f,29f,15f);path(7f,13f,7f,28f,13f,28f,13f,19f,19f,19f,19f,28f,25f,28f,25f,13f)}
        11->{rect(12f,3f,20f,19f);c.drawArc(8f,9f,24f,24f,0f,180f,false,p);line(16f,24f,16f,29f);line(11f,29f,21f,29f)}
        12->{rect(5f,4f,19f,28f);rect(8f,7f,16f,14f);path(19f,17f,23f,17f,23f,25f,28f,25f,28f,11f,24f,7f)}
        13->{path(10f,28f,10f,4f,21f,4f,25f,8f,25f,15f,21f,19f,10f,19f)}
        14->{path(18f,3f,7f,18f,15f,18f,13f,29f,26f,12f,18f,12f,18f,3f)}
        15->{rect(5f,8f,23f,23f);c.drawArc(19f,9f,30f,20f,-90f,180f,false,p);line(3f,27f,27f,27f)}
        16->{c.drawCircle(16f,16f,8f,p);c.drawCircle(16f,16f,3f,p);for(i in 0..7){val a=i*Math.PI/4;line((16+9*kotlin.math.cos(a)).toFloat(),(16+9*kotlin.math.sin(a)).toFloat(),(16+13*kotlin.math.cos(a)).toFloat(),(16+13*kotlin.math.sin(a)).toFloat())}}
        else->{line(5f,8f,27f,8f);line(5f,16f,27f,16f);line(5f,24f,27f,24f)}
      };c.restore()
    }
  }
  private fun visual(id:Int,tint:Int):View {
    val pkg=when(id){1->"com.google.android.youtube";2->"com.google.android.apps.youtube.music";8->"com.google.android.apps.maps";else->null}
    val drawable=pkg?.let{runCatching{packageManager.getApplicationIcon(it)}.getOrNull()}
    if(drawable!=null)return ImageView(this).apply{setImageDrawable(drawable);scaleType=ImageView.ScaleType.FIT_CENTER}
    return symbol(id,tint)
  }
  override fun onCreate(b:Bundle?){super.onCreate(b);lineup=lineupStore.load();window.statusBarColor=0xff101114.toInt();window.navigationBarColor=0xff101114.toInt()
    val items=listOf<Pair<String,()->Unit>>("TV / IPTV" to {tv()},"YouTube" to {web("https://www.youtube.com")},"YT Müzik" to {web("https://music.youtube.com")},"Telefonu Kullan" to {window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);toast("Ekran açık tutuluyor")},"Ekran Yansıtma" to {passengerDisplay()},"Radyo" to {radio()},"Medya" to {local()},"Web" to {ask("HTTPS adresi","https://www.google.com"){web(it)}},"Yol Tarifi" to {AlertDialog.Builder(this).setItems(arrayOf("Ev","İş","Ev düzenle","İş düzenle")){_,i->val key=if(i%2==0)"Ev" else "İş";if(i<2)nav(key)else ask(key,prefs.getString(key,"").orEmpty()){prefs.edit().putString(key,it).apply()}}.show()},"Arabam nerede?" to {parking()},"TÜRKSAT" to {showSatellite()},"Uyarılar" to {showWarnings()})
    val colors=intArrayOf(0xffe7b65e.toInt(),0xffef8490.toInt(),0xffc0c8d2.toInt(),0xff70d4e8.toInt(),0xff80b9f0.toInt(),0xff64d8b7.toInt(),0xffb9a0ed.toInt(),0xff77cfe1.toInt(),0xff94d9a0.toInt(),0xff94d9a0.toInt(),0xff70d4e8.toInt(),0xfff0bd80.toInt())
    val subs=listOf("Canlı TV ve IPTV","Video izle","YouTube Müzik","Ekranı açık tut","Bağımsız yolcu ekranı","İnternet Radyoları","Video ve müzikler","Tarayıcı ve Medya","Ev, iş ve kayıtlı yerler","Park konumu","Uydu yayın kataloğu","Uygulama ve yayın durumu")
    val root=LinearLayout(this).apply{orientation=0;setBackgroundColor(0xff121417.toInt())};val rail=LinearLayout(this).apply{orientation=1;gravity=Gravity.CENTER_HORIZONTAL;background=bg(0xff41474a.toInt(),0xff25292c.toInt(),0)};root.addView(rail,LinearLayout.LayoutParams(dp(64),-1));val body=LinearLayout(this).apply{orientation=1;setPadding(dp(10),dp(8),dp(8),dp(6))};root.addView(body,LinearLayout.LayoutParams(0,-1,1f))
    fun iconButton(id:Int,tint:Int,desc:String,action:()->Unit)=visual(id,tint).apply{contentDescription=desc;background=bg(0xff353638.toInt(),0xff191b1e.toInt(),14);setPadding(dp(9),dp(9),dp(9),dp(9));setOnClickListener{animateTap(it,action)}}
    val scroll=ScrollView(this).apply{isFillViewport=false};val cards=LinearLayout(this).apply{orientation=1};scroll.addView(cards)
    val railScroll=ScrollView(this);val railItems=LinearLayout(this).apply{orientation=1;gravity=Gravity.CENTER_HORIZONTAL};railScroll.addView(railItems);rail.addView(railScroll,LinearLayout.LayoutParams(-1,-1));val ids=listOf(10,11,0,1,2,3,4,5,6,7,17);ids.forEach{id->val action:()->Unit=when(id){10->{ {home()} };11->{ {voice()} };17->{ {AlertDialog.Builder(this).setItems(items.map{it.first}.toTypedArray()){_,i->items[i].second()}.show()} };else->items[id].second};railItems.addView(iconButton(id,if(id==1)colors[1] else gold,if(id in 0..9)items[id].first else if(id==10)"Ana ekran" else if(id==11)"Sesli komut" else "Menü",action),LinearLayout.LayoutParams(dp(48),dp(48)).apply{topMargin=dp(7)})}
    val header=LinearLayout(this).apply{gravity=Gravity.CENTER_VERTICAL};val info=LinearLayout(this).apply{orientation=1};val logo=ImageView(this).apply{setImageResource(R.drawable.ic_ayaz);scaleType=ImageView.ScaleType.FIT_CENTER;contentDescription="ANDRO LEVO AYAZ"};header.addView(logo,LinearLayout.LayoutParams(dp(52),dp(52)));val clock=label("",17f,Color.WHITE,true);val date=label("",11f,0xffaeb1b6.toInt());info.addView(clock);info.addView(date);header.addView(info,LinearLayout.LayoutParams(0,-2,1f));header.addView(iconButton(3,Color.WHITE,"Ekran açık tut"){window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)},LinearLayout.LayoutParams(dp(48),dp(48)));header.addView(iconButton(16,Color.WHITE,"Ayarlar"){settings()},LinearLayout.LayoutParams(dp(48),dp(48)));header.addView(iconButton(11,gold,"Sesli komut"){voice()},LinearLayout.LayoutParams(dp(48),dp(48)));body.addView(header,LinearLayout.LayoutParams(-1,dp(64)))
    val tick=object:Runnable{override fun run(){val h=java.util.Calendar.getInstance().get(java.util.Calendar.HOUR_OF_DAY);clock.text=(when(h){in 6..11->"Günaydın";in 12..17->"İyi günler";in 18..22->"İyi akşamlar";else->"İyi geceler"})+"  "+java.text.SimpleDateFormat("HH:mm",java.util.Locale("tr")).format(java.util.Date());date.text=java.text.SimpleDateFormat("d MMMM EEEE",java.util.Locale("tr")).format(java.util.Date());handler.postDelayed(this,1000)}};handler.post(tick)
    val columns=if(resources.configuration.screenWidthDp>=900)4 else if(resources.configuration.screenWidthDp>=600)3 else 2;for(i in items.indices step columns){val row=LinearLayout(this);for(j in i until minOf(i+columns,items.size)){val tint=colors[j];val card=LinearLayout(this).apply{orientation=1;setPadding(dp(10),dp(10),dp(10),dp(9));background=bg((tint and 0x00ffffff) or 0x33000000,0xff141619.toInt());setOnClickListener{animateTap(it,items[j].second)};contentDescription=items[j].first};val top=LinearLayout(this).apply{gravity=Gravity.CENTER_VERTICAL};val sym=when(j){10->turksatLogo();11->AyazIcon(this,"warning",tint);else->visual(j,tint)}.apply{background=bg((tint and 0x00ffffff) or 0x44000000,0xff303438.toInt(),10,tint)};top.addView(sym,LinearLayout.LayoutParams(dp(56),dp(56)));top.addView(View(this),LinearLayout.LayoutParams(0,1,1f));top.addView(label("›",26f,tint,true),LinearLayout.LayoutParams(dp(20),-2));card.addView(top);card.addView(View(this),LinearLayout.LayoutParams(1,0,1f));card.addView(label(items[j].first.substringBefore(" /"),15f,Color.WHITE,true));card.addView(label(subs[j],11f,0xffb9bcc1.toInt()));row.addView(card,LinearLayout.LayoutParams(0,dp(132),1f).apply{setMargins(dp(3),dp(3),dp(3),dp(3))})};cards.addView(row)}
    homeView=scroll;host=FrameLayout(this);host.addView(scroll);body.addView(host,LinearLayout.LayoutParams(-1,0,1f));railView=rail;headerView=header;val bar=LinearLayout(this);val quick=listOf<Pair<String,()->Unit>>("Ev" to {nav("Ev")},"Yakıt" to {search("akaryakıt")},"Park" to {search("otopark")},"Şarj" to {search("şarj istasyonu")},"Mola" to {search("kafe")});quick.forEachIndexed{i,q->bar.addView(iconButton(listOf(10,12,13,14,15)[i],gold,q.first,q.second),LinearLayout.LayoutParams(0,dp(52),1f).apply{setMargins(dp(2),dp(5),dp(2),dp(5))})};bottomView=bar;body.addView(bar);body.addView(label("ANDRO LEVO • AYAZ",19f,Color.WHITE,true).apply{gravity=Gravity.CENTER_VERTICAL;setPadding(dp(14),0,0,0);background=bg(0xff292c30.toInt(),0xff15171a.toInt(),22)},LinearLayout.LayoutParams(-1,dp(40)));setContentView(root);footerView=body.getChildAt(body.childCount-1)
    if(intent.action=="android.media.action.MEDIA_PLAY_FROM_SEARCH") radio() else handler.post {if(!isFinishing&&!isDestroyed)offerRestore()}
  }
  private lateinit var host:FrameLayout
  private lateinit var homeView:View
  private lateinit var railView:View
  private lateinit var headerView:View
  private lateinit var bottomView:View
  private lateinit var footerView:View
  private var panel:LinearLayout?=null
  private var browser:android.webkit.WebView?=null
  private var engine:androidx.media3.exoplayer.ExoPlayer?=null
  private var full=false
  private var customVideo:View?=null
  private var customCallback:android.webkit.WebChromeClient.CustomViewCallback?=null
  private var videoOverlay:FrameLayout?=null
  private var webTools:View?=null
  private var sectionBar:View?=null
  private var playerBar:View?=null
  private fun turksatLogo()=ImageView(this).apply{
      scaleType=ImageView.ScaleType.FIT_CENTER;setPadding(dp(4),dp(4),dp(4),dp(4));contentDescription="Türksat"
      com.bumptech.glide.Glide.with(this@MainActivity).load("https://www.turksat.com.tr/static/docs/turksat_logotip_cmyk-01.png").placeholder(R.drawable.ic_satellite).error(R.drawable.ic_satellite).fitCenter().into(this)
  }
  private val health by lazy {getSharedPreferences("ayaz_playback_health",0)}
  private fun showWarnings(){
      val p=section("Uyarılar")
      val box=LinearLayout(this).apply{orientation=1;setPadding(dp(14),dp(12),dp(14),dp(12))}
      val scroll=ScrollView(this);scroll.addView(box);p.addView(scroll,LinearLayout.LayoutParams(-1,0,1f))
      fun item(title:String,body:String){
          box.addView(label(title,17f,0xffd6f5ff.toInt(),true))
          box.addView(TextView(this).apply{text=body;textSize=14f;setTextColor(0xffc5d1d8.toInt());setPadding(0,dp(6),0,dp(17))})
      }
      item("Yedekleme",if(backupPrefs.contains("uri"))"Kalıcı yedek konumu seçili. Yazma hatası bildirilirse yeniden seçin." else "Uygulama kaldırılmadan önce kanal listesinin JSON yedeğini oluşturun.")
      val errors=health.all.filter{it.key.startsWith("status:")&&it.value=="failed"}.keys.take(25)
      item("Yayınlar",if(errors.isEmpty())"Kaydedilmiş son oynatma hatası yok. Bu, bütün kanalların doğrulandığı anlamına gelmez." else "Son denemede açılamayan "+errors.size+" kanal durumu kayıtlı: "+errors.joinToString(", "){it.removePrefix("status:").substringAfter(':')})
      item("Araç koşulları","Bu uygulama araç arıza sensörü veya sürüş güvenliği denetleyicisi değildir. Kritik gerçek araç uyarılarında aracın kendi gösterge panelini esas alın.")
      addIconRows(box,listOf(Triple("backup","Yedekle veya geri yükle",{backupMenu()}),Triple("list","Kanal listesi",{showUnified(false)})))
  }
  private fun landscape()=resources.configuration.orientation==android.content.res.Configuration.ORIENTATION_LANDSCAPE
  private fun closeVideo(){val cb=customCallback;customCallback=null;videoOverlay?.let{it.removeAllViews();host.removeView(it)};videoOverlay=null;customVideo=null;panel?.visibility=View.VISIBLE;cb?.onCustomViewHidden();fullscreen(panel!=null&&landscape())}
  private var generation=0
  private val usage by lazy {getSharedPreferences("channel_usage",0)}
  private val lineupStore by lazy {AyazStore(this)}
  private var lineup=AyazLineup()
  private val backupPrefs by lazy {getSharedPreferences("ayaz_backup_target",0)}
  private val backupExecutor=java.util.concurrent.Executors.newSingleThreadExecutor()
  private var currentSection=""
  private var floatingNav:LinearLayout?=null
  private var navActions:List<Triple<String,String,()->Unit>> = emptyList()
  private var pointerDown=false
  private var holdingNav=false
  private var fromNav=false
  private var touchX=0f
  private var touchY=0f
  private var videoConfirmed=false
  private val alwaysNav get()=prefs.getBoolean("nav_always",false)
  private val holdMs get()=2000L
  private val hideMs get()=500L
  private val hideNavigation=Runnable{if(!pointerDown&&!alwaysNav){floatingNav?.animate()?.cancel();floatingNav?.visibility=View.GONE}}
  private val showNavigation=Runnable{if(pointerDown&&panel!=null&&!fromNav){holdingNav=true;revealNavigation()}}
  private fun revealNavigation(){
      val bar=floatingNav?:return
      handler.removeCallbacks(hideNavigation);bar.bringToFront();bar.animate().cancel();if(bar.visibility!=View.VISIBLE){bar.alpha=0f;bar.visibility=View.VISIBLE;bar.animate().alpha(1f).setDuration(110).start()}else bar.alpha=1f
  }
  private fun scheduleHide(){handler.removeCallbacks(hideNavigation);if(!alwaysNav)handler.postDelayed(hideNavigation,hideMs)}
  private fun removeNavigation(){handler.removeCallbacks(showNavigation);handler.removeCallbacks(hideNavigation);floatingNav?.let{host.removeView(it)};floatingNav=null;navActions=emptyList();pointerDown=false;holdingNav=false;fromNav=false}
  private fun iconButton(name:String,desc:String,action:()->Unit):View=AyazIcon(this,name,0xffd6f5ff.toInt()).apply{
      contentDescription=desc;tooltipText=desc;isClickable=true;isFocusable=true
      val shape=bg(0xff263c4d.toInt(),0xff101923.toInt(),15,0xff527488.toInt())
      val ripple=android.graphics.drawable.RippleDrawable(android.content.res.ColorStateList.valueOf(0x553cc9ed),shape,null)
      background=ripple;minimumWidth=dp(52);minimumHeight=dp(52);layoutParams=LinearLayout.LayoutParams(dp(52),dp(52))
      setOnClickListener{action();if(panel!=null){pointerDown=false;scheduleHide()}}
  }
  private fun addIconRows(container:LinearLayout,actions:List<Triple<String,String,()->Unit>>){
      val columns=((resources.configuration.screenWidthDp-16)/58).coerceIn(1,actions.size.coerceAtLeast(1))
      for(chunk in actions.chunked(columns)){
          val row=LinearLayout(this).apply{gravity=Gravity.CENTER;orientation=LinearLayout.HORIZONTAL}
          chunk.forEach{(symbol,desc,callback)->row.addView(iconButton(symbol,desc,callback),LinearLayout.LayoutParams(dp(52),dp(52)).apply{setMargins(dp(3),dp(3),dp(3),dp(3))})}
          container.addView(row,LinearLayout.LayoutParams(-1,-2))
      }
  }
  private fun defaultNav():List<Triple<String,String,()->Unit>> = listOf(
      Triple("home","Ana ekran",{home()}),
      Triple("back","Geri",{onBackPressed()}),
      Triple("full","Tam ekran / normal ekran",{if(customVideo!=null)closeVideo() else fullscreen(!full)}))
  private fun installNavigation(actions:List<Triple<String,String,()->Unit>> = defaultNav()){
      val wasVisible=floatingNav?.visibility==View.VISIBLE
      floatingNav?.let{host.removeView(it)};navActions=actions
      val bar=LinearLayout(this).apply{orientation=1;gravity=Gravity.CENTER;background=bg(0xf0111821.toInt(),0xe9172734.toInt(),18,0xff42657b.toInt());setPadding(dp(4),dp(3),dp(4),dp(3))}
      addIconRows(bar,actions)
      val params=FrameLayout.LayoutParams(-1,-2,Gravity.BOTTOM).apply{setMargins(dp(4),0,dp(4),dp(4))}
      host.addView(bar,params);floatingNav=bar;bar.visibility=if(alwaysNav||wasVisible)View.VISIBLE else View.GONE
      if(wasVisible&&!alwaysNav)scheduleHide()
  }
  private fun fullscreen(value:Boolean){
      full=value;val isHome=panel==null
      listOf(railView,headerView,bottomView,footerView).forEach{it.visibility=if(isHome)View.VISIBLE else View.GONE}
      sectionBar?.visibility=if(value||engine!=null||customVideo!=null)View.GONE else View.VISIBLE
      webTools?.visibility=if(value)View.GONE else View.VISIBLE
      window.decorView.systemUiVisibility=if(value)5894 else 0
      floatingNav?.bringToFront()
  }
  private fun clearPanel(){
      removeNavigation();if(customVideo!=null)closeVideo();webTools=null;sectionBar=null;playerBar=null
      generation++;engine?.release();engine=null
      browser?.let{(it.parent as? ViewGroup)?.removeView(it);it.destroy()};browser=null
      panel?.let{host.removeView(it)};panel=null
  }
  private fun home(){clearPanel();fullscreen(false);homeView.visibility=View.VISIBLE;currentSection=""}
  private fun control(t:String,action:()->Unit):View{
    val symbol=when(t){"⌂"->"home";"⛶"->"full";"‹ Önceki"->"previous";"Sonraki ›"->"next";"Liste"->"list";"Kategori"->"filter";"A-Z / Popüler"->"sort";"Tümü / Yayın"->"filter";"Ara"->"search";"↻"->"refresh";"+"->"plus";"‹"->"back";"🎙"->"mic";else->null}
    if(symbol!=null)return iconButton(symbol,t,action)
    // Text remains only for semantic category tabs, not navigation icons.
    return Button(this).apply{text=t;isAllCaps=false;isSingleLine=true;textSize=13f;setTextColor(Color.WHITE);setOnClickListener{action()}}
  }
  private fun section(t:String):LinearLayout{
      clearPanel();currentSection=t;homeView.visibility=View.GONE
      val p=LinearLayout(this).apply{orientation=1;setBackgroundColor(0xff101820.toInt())};panel=p;host.addView(p,FrameLayout.LayoutParams(-1,-1))
      val title=label(t,20f,0xffd6f5ff.toInt(),true).apply{setPadding(dp(14),dp(9),dp(12),dp(9))}
      p.addView(title,LinearLayout.LayoutParams(-1,-2));sectionBar=title;fullscreen(false);installNavigation()
      return p
  }
  override fun dispatchTouchEvent(ev:MotionEvent):Boolean{
      if(panel==null)return super.dispatchTouchEvent(ev)
      when(ev.actionMasked){
          MotionEvent.ACTION_DOWN->{
              touchX=ev.rawX;touchY=ev.rawY;pointerDown=true;holdingNav=false
              val rect=android.graphics.Rect();val nav=floatingNav
              fromNav=nav?.visibility==View.VISIBLE&&nav.getGlobalVisibleRect(rect)&&rect.contains(ev.rawX.toInt(),ev.rawY.toInt())
              handler.removeCallbacks(hideNavigation);handler.removeCallbacks(showNavigation)
              // Preserve editable fields and existing content gestures by cancelling only a completed hold.
              if(!fromNav)handler.postDelayed(showNavigation,holdMs)
          }
          MotionEvent.ACTION_POINTER_DOWN->{handler.removeCallbacks(showNavigation)}
          MotionEvent.ACTION_MOVE->{if(kotlin.math.abs(ev.rawX-touchX)>dp(12)||kotlin.math.abs(ev.rawY-touchY)>dp(12))handler.removeCallbacks(showNavigation)}
          MotionEvent.ACTION_UP,MotionEvent.ACTION_CANCEL->{
              handler.removeCallbacks(showNavigation);pointerDown=false
              if(holdingNav&&!fromNav){
                  holdingNav=false;val cancel=MotionEvent.obtain(ev);cancel.action=MotionEvent.ACTION_CANCEL
                  super.dispatchTouchEvent(cancel);cancel.recycle();scheduleHide();return true
              }
              val r=super.dispatchTouchEvent(ev);scheduleHide();return r
          }
      }
      return super.dispatchTouchEvent(ev)
  }
  private fun showWeb(url:String){
    if(!url.startsWith("https://")){toast("HTTPS adresi gerekli");return}
    val youtube=android.net.Uri.parse(url).host in listOf("www.youtube.com","m.youtube.com","youtube.com")
    if(youtube&&!videoConfirmed){AlertDialog.Builder(this).setTitle("Güvenli video kullanımı").setMessage("Yalnızca park hâlinde veya sürücünün görüş alanı dışındaki yolcu ekranında izleyin.").setPositiveButton("Uygun koşullardayım"){_,_->videoConfirmed=true;showWeb(url)}.setNegativeButton("Vazgeç",null).show();return}
    val p=section(if(youtube)"YouTube" else "Web / Medya")
    val w=android.webkit.WebView(this);browser=w
    w.isLongClickable=false;w.settings.javaScriptEnabled=true;w.settings.domStorageEnabled=true;w.settings.allowFileAccess=false;w.settings.allowContentAccess=false;w.settings.mixedContentMode=android.webkit.WebSettings.MIXED_CONTENT_NEVER_ALLOW
    w.webViewClient=object:android.webkit.WebViewClient(){override fun shouldOverrideUrlLoading(v:android.webkit.WebView,r:android.webkit.WebResourceRequest)=r.url.scheme!="https"}
    w.webChromeClient=object:android.webkit.WebChromeClient(){
      override fun onShowCustomView(v:View,cb:CustomViewCallback){if(customVideo!=null){cb.onCustomViewHidden();return};customVideo=v;customCallback=cb;val overlay=FrameLayout(this@MainActivity).apply{setBackgroundColor(Color.BLACK)};videoOverlay=overlay;panel?.visibility=View.GONE;host.addView(overlay,FrameLayout.LayoutParams(-1,-1));overlay.addView(v,FrameLayout.LayoutParams(-1,-1));fullscreen(true);floatingNav?.bringToFront()}
      override fun onHideCustomView(){if(customVideo!=null)closeVideo()}
    }
    if(youtube){
      val tools=LinearLayout(this).apply{orientation=1};webTools=tools
      val searchBar=LinearLayout(this).apply{gravity=Gravity.CENTER_VERTICAL};val query=EditText(this).apply{hint="Ne izlemek istersin?";setSingleLine(true);imeOptions=android.view.inputmethod.EditorInfo.IME_ACTION_SEARCH;textSize=15f}
      fun find(q:String){if(q.isNotBlank()){w.loadUrl("https://m.youtube.com/results?search_query="+Uri.encode(q));(getSystemService(INPUT_METHOD_SERVICE) as android.view.inputmethod.InputMethodManager).hideSoftInputFromWindow(query.windowToken,0);query.clearFocus()}}
      searchBar.addView(control("‹"){if(w.canGoBack())w.goBack()else home()});searchBar.addView(query,LinearLayout.LayoutParams(0,-2,1f));searchBar.addView(control("Ara"){find(query.text.toString())});query.setOnEditorActionListener{_,_,_->find(query.text.toString());true};searchBar.addView(control("🎙"){try{startActivityForResult(Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,RecognizerIntent.LANGUAGE_MODEL_FREE_FORM).putExtra(RecognizerIntent.EXTRA_LANGUAGE,"tr-TR"),14)}catch(e:Exception){toast("Ses tanıma kullanılamıyor")}});tools.addView(searchBar)
      val tabs=HorizontalScrollView(this).apply{isHorizontalScrollBarEnabled=false};val strip=LinearLayout(this);listOf("Önerilenler","Senin için","Müzik","Abonelikler","Haber","Spor").forEach{t->strip.addView(control(t){when(t){"Önerilenler","Senin için"->w.loadUrl("https://m.youtube.com/");"Abonelikler"->w.loadUrl("https://m.youtube.com/feed/subscriptions");else->find(t)}})};tabs.addView(strip);tools.addView(tabs);p.addView(tools);tools.visibility=if(full)View.GONE else View.VISIBLE
    }
    installNavigation(listOf(Triple("home","Ana ekran",{home()}),Triple("back","Geri",{if(customVideo!=null)closeVideo()else if(w.canGoBack())w.goBack()else home()}),Triple("forward","İleri",{if(w.canGoForward())w.goForward()}),Triple("refresh","Yenile",{w.reload()}),Triple("full","Tam ekran",{if(customVideo!=null)closeVideo()else fullscreen(!full)})))
    p.addView(w,LinearLayout.LayoutParams(-1,0,1f));w.loadUrl(if(youtube&&url=="https://www.youtube.com")"https://m.youtube.com/" else url)
  }
  private fun showPlayer(urls:List<String>,index:Int,radioMode:Boolean=false,tvChannels:List<Channel> = emptyList(),satellite:Boolean=false){
    if(urls.isEmpty())return
    if(!radioMode&&!videoConfirmed){
      AlertDialog.Builder(this).setTitle("Güvenli video kullanımı").setMessage("Video yalnızca araç park hâlindeyken veya sürücünün göremediği izinli yolcu ekranında izlenmelidir.").setPositiveButton("Uygun koşullardayım"){_,_->videoConfirmed=true;showPlayer(urls,index,radioMode,tvChannels,satellite)}.setNegativeButton("Vazgeç",null).show();return
    }
    val p=section(if(radioMode)"Radyo" else if(satellite)"TÜRKSAT" else if(tvChannels.isNotEmpty())"TV / IPTV" else "Medya")
    val surface=FrameLayout(this);p.addView(surface,LinearLayout.LayoutParams(-1,0,1f))
    val view=androidx.media3.ui.PlayerView(this);view.useController=false;surface.addView(view,FrameLayout.LayoutParams(-1,-1));view.keepScreenOn=true
    val e=androidx.media3.exoplayer.ExoPlayer.Builder(this).build();engine=e;view.player=e
    e.setAudioAttributes(androidx.media3.common.AudioAttributes.DEFAULT,true);e.setHandleAudioBecomingNoisy(true)
    fullscreen(!radioMode)
    val message=label("",16f,Color.WHITE,true).apply{gravity=Gravity.CENTER;setPadding(dp(10),dp(8),dp(10),dp(8));setBackgroundColor(0xb800111a.toInt());maxLines=3;visibility=View.GONE}
    surface.addView(message,FrameLayout.LayoutParams(-1,-2,Gravity.TOP))
    var messageSerial=0
    fun notice(s:String,sticky:Boolean=false){messageSerial++;val serial=messageSerial;message.text=s;message.visibility=View.VISIBLE;if(!sticky)handler.postDelayed({if(engine===e&&serial==messageSerial)message.visibility=View.GONE},1600)}
    val media=urls.map{androidx.media3.common.MediaItem.fromUri(it)}
    var current=index.coerceIn(urls.indices)
    var alternative=0;var retry=0
    fun currentChannel()=tvChannels.getOrNull(current)
    fun channelId()=currentChannel()?.let{AyazIdentity.id(it.title,radioMode)}
    fun start(i:Int){
      current=(i+urls.size)%urls.size;alternative=0;retry=0
      val title=currentChannel()?.title ?: if(radioMode)"Radyo" else "Medya"
      prefs.edit().putString("last_channel",channelId().orEmpty()).apply()
      notice("${current+1}/${urls.size}  •  $title\nYayın bağlanıyor…",true)
      e.setMediaItem(media[current]);e.prepare();e.play()
    }
    fun list(){if(tvChannels.isNotEmpty())showUnified(satellite)else if(radioMode)showCatalog(true)else home()}
    fun nav(){
        val actions=mutableListOf(Triple("home","Ana ekran",{home()}),Triple("back","Geri",{list()}),
          Triple("previous","Önceki kanal",{start(current-1);nav()}),Triple("list","Kanal listesi",{list()}),Triple("next","Sonraki kanal",{start(current+1);nav()}))
        val id=channelId()
        if(id!=null)actions.add(Triple(if(id in lineup.favorites)"star_on" else "star","Favori"){toggleFavorite(id);nav()})
        actions.add(Triple(if(e.playWhenReady)"pause" else "play","Oynat / duraklat"){if(e.playWhenReady)e.pause()else e.play();nav()})
        actions.add(Triple(if(e.volume==0f)"mute" else "volume","Sesi aç / kapat",{e.volume=if(e.volume==0f)1f else 0f;nav()}))
        actions.add(Triple("refresh","Yayını yeniden dene",{start(current)}))
        actions.add(Triple(if(full)"restore" else "full","Tam ekran / normal ekran",{fullscreen(!full);nav()}))
        installNavigation(actions)
    }
    e.addListener(object:androidx.media3.common.Player.Listener{
      override fun onIsPlayingChanged(playing:Boolean){if(playing){val title=currentChannel()?.title ?: "Medya";notice(title);val key=channelId()?:urls[current];channelId()?.let{health.edit().putString("status:"+it,"played").putLong("time:"+it,System.currentTimeMillis()).apply()};usage.edit().putLong(key,usage.getLong(key,0)+1).apply()}}
      override fun onPlayerError(error:androidx.media3.common.PlaybackException){
        val snapshot=current;val alternatives=currentChannel()?.alternatives.orEmpty().filter(AyazIdentity::sourceAllowed)
        if(alternative<alternatives.size){
          val source=alternatives[alternative++];notice("Alternatif yayın deneniyor…",true)
          handler.postDelayed({if(engine===e&&current==snapshot&&e.playerError!=null){e.setMediaItem(androidx.media3.common.MediaItem.fromUri(source));e.prepare();e.play()}},600)
        } else if(retry++<1){handler.postDelayed({if(engine===e&&current==snapshot&&e.playerError!=null){e.prepare();e.play()}},1000)}
        else {channelId()?.let{health.edit().putString("status:"+it,"failed").putLong("time:"+it,System.currentTimeMillis()).apply()};notice("Bu kaynak açılamadı. Liste veya yeniden dene simgesini kullanın.",true)}
      }
    })
    val touch=View(this).apply{contentDescription="Video: iki saniye basılı tutarak kontrolleri açın";isClickable=true}
    surface.addView(touch,FrameLayout.LayoutParams(-1,-1));message.bringToFront()
    val audio=getSystemService(AUDIO_SERVICE) as android.media.AudioManager
    var x=0f;var y=0f;var startVolume=0;var startBrightness=.5f;var lastTap=0L
    touch.setOnTouchListener{v,event->when(event.actionMasked){
      MotionEvent.ACTION_DOWN->{x=event.x;y=event.y;startVolume=audio.getStreamVolume(android.media.AudioManager.STREAM_MUSIC);startBrightness=window.attributes.screenBrightness.takeIf{it>=0f}?:.5f;true}
      MotionEvent.ACTION_MOVE->true
      MotionEvent.ACTION_UP->{
        val dx=event.x-x;val dy=event.y-y;val ax=kotlin.math.abs(dx);val ay=kotlin.math.abs(dy);val zone=x/v.width.coerceAtLeast(1)
        when{
          ax>dp(65)&&ax>ay*1.3f&&urls.size>1->{start(current+if(dx<0)1 else -1);nav()}
          ay>dp(55)&&ay>ax*1.3f->{val delta=-dy/v.height.coerceAtLeast(1);if(zone<.33f){val a=window.attributes;a.screenBrightness=(startBrightness+delta).coerceIn(.05f,1f);window.attributes=a}else if(zone>.67f){val max=audio.getStreamMaxVolume(android.media.AudioManager.STREAM_MUSIC);runCatching{audio.setStreamVolume(android.media.AudioManager.STREAM_MUSIC,(startVolume+delta*max).toInt().coerceIn(0,max),android.media.AudioManager.FLAG_SHOW_UI)}}}
          ax<dp(12)&&ay<dp(12)->{val now=SystemClock.elapsedRealtime();if(now-lastTap in 1..300){fullscreen(!full);nav();lastTap=0L}else lastTap=now}
        };true
      }
      MotionEvent.ACTION_CANCEL->true
      else->true
    }}
    start(current);nav()
  }
  private fun toggleFavorite(id:String){
    val f=lineup.favorites.toMutableSet();if(!f.add(id))f.remove(id)
    saveLineup(lineup.copy(favorites=f))
  }
  private fun saveLineup(s:AyazLineup):Boolean{
    if(!lineupStore.save(s)){toast("Kanal düzeni kaydedilemedi");return false}
    lineup=s
    backupPrefs.getString("uri",null)?.let{writeLineupBackup(Uri.parse(it),s,false)}
    return true
  }
  private fun writeLineupBackup(uri:Uri,s:AyazLineup,announce:Boolean){
    val bytes=AyazStore.export(s).toByteArray(Charsets.UTF_8)
    backupExecutor.execute{
      val result=runCatching{contentResolver.openOutputStream(uri,"wt")?.use{it.write(bytes);it.flush()}?:error("Dosya açılamadı")}
      runOnUiThread{if(!isDestroyed){if(result.isFailure)toast("Yedek yazılamadı. Yedek konumunu tekrar seçin.")else if(announce)toast("AYAZ kanal yedeği kaydedildi")}}
    }
  }
  private fun backupMenu(){
    val options=arrayOf("Kalıcı JSON yedeği oluştur / otomatik yaz","Önceki kanal listesini geri yükle","Otomatik yedek konumunu ayır")
    AlertDialog.Builder(this).setTitle("Kanal hafızası ve yedek").setItems(options){_,i->when(i){
      0->startActivityForResult(Intent(Intent.ACTION_CREATE_DOCUMENT).setType("application/json").addCategory(Intent.CATEGORY_OPENABLE).putExtra(Intent.EXTRA_TITLE,"ANDRO_LEVO_AYAZ_BACKUP.json").addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_GRANT_WRITE_URI_PERMISSION or Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION),70)
      1->restorePicker()
      2->{val old=backupPrefs.getString("uri",null);backupPrefs.edit().remove("uri").apply();if(old!=null)runCatching{contentResolver.releasePersistableUriPermission(Uri.parse(old),Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_GRANT_WRITE_URI_PERMISSION)};toast("Otomatik yedek bağlantısı kaldırıldı; belge silinmedi")}
    }}.setNegativeButton("Kapat",null).show()
  }
  private fun restorePicker(){startActivityForResult(Intent(Intent.ACTION_OPEN_DOCUMENT).setType("*/*").addCategory(Intent.CATEGORY_OPENABLE),71)}
  private fun offerRestore(){
    if(lineupStore.hasProfile()||backupPrefs.getBoolean("offered",false))return
    backupPrefs.edit().putBoolean("offered",true).apply()
    AlertDialog.Builder(this).setTitle("Önceki kanal düzeniniz var mı?").setMessage("Yeniden kurulum yaptıysanız ANDRO_LEVO_AYAZ_BACKUP.json dosyanızı seçerek sıra, favori ve gizlenen kanallarınızı geri getirebilirsiniz.").setPositiveButton("Yedek seç"){_,_->restorePicker()}.setNegativeButton("Yeni liste",null).show()
  }
  private fun readDocument(uri:Uri,max:Int):String{
    val stream=contentResolver.openInputStream(uri)?:error("Dosya açılamadı")
    return stream.use{input->val out=java.io.ByteArrayOutputStream();val b=ByteArray(16384);while(true){val n=input.read(b);if(n<0)break;require(out.size()+n<=max);out.write(b,0,n)};out.toString("UTF-8")}
  }
  private fun handleAyazResult(r:Int,c:Int,d:Intent?):Boolean{
    if(r !in 70..72)return false
    if(c!=RESULT_OK)return true
    val resultIntent=d?:return true;val uri=resultIntent.data?:return true
    when(r){
      70->{
        val flags=resultIntent.flags and (Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_GRANT_WRITE_URI_PERMISSION)
        val persisted=runCatching{contentResolver.takePersistableUriPermission(uri,flags);(flags and Intent.FLAG_GRANT_WRITE_URI_PERMISSION)!=0}.getOrDefault(false)
        if(persisted)backupPrefs.edit().putString("uri",uri.toString()).apply()else toast("Bu belge sağlayıcısı kalıcı izin vermedi. Tek seferlik yedek deneniyor.")
        writeLineupBackup(uri,lineup,true)
      }
      71->{
        backupExecutor.execute{
          val restored=runCatching{AyazStore.restore(readDocument(uri,2_000_000))}
          runOnUiThread{if(!isDestroyed){restored.onSuccess{s->
            AlertDialog.Builder(this).setTitle("Kanal düzeni bulundu").setMessage("${s.order.size} sıra kaydı, ${s.favorites.size} favori, ${s.hidden.size} gizli kanal. Mevcut kanal düzenini bu yedekle değiştirilsin mi?").setPositiveButton("Geri yükle"){_,_->if(saveLineup(s)){toast("Önceki kanal düzeniniz geri yüklendi");showUnified(false)}}.setNegativeButton("Vazgeç",null).show()
          }.onFailure{toast("Yedek geçersiz veya bozuk. Mevcut düzen korundu.")}}}
        }
      }
      72->{
        backupExecutor.execute{
          val parsed=runCatching{M3uParser.parse(readDocument(uri,5_000_000)).filter{AyazIdentity.sourceAllowed(it.url)}.also{require(it.isNotEmpty())}}
          runOnUiThread{if(!isDestroyed){parsed.onSuccess{items->
            val cache=getSharedPreferences("catalog",0)
            val previous=cache.getString("custom_tv","").orEmpty()
            val addition=items.joinToString("\n"){ "#EXTINF:-1,"+it.title.replace('\n',' ').replace('\r',' ')+"\n"+it.url }
            val all=M3uParser.parse(previous+"\n"+addition).distinctBy{it.title to it.url}
            cache.edit().putString("custom_tv",all.joinToString("\n"){"#EXTINF:-1,"+it.title+"\n"+it.url}).apply();toast("${items.size} yayın kaynağı alındı");showUnified(false)
          }.onFailure{toast("Geçerli HTTPS/RTSP M3U kaydı bulunamadı.")}}}
        }
      }
    };return true
  }
  private val satelliteRecords by lazy {
    val data=org.json.JSONArray(assets.open("turksat.json").bufferedReader().use{it.readText()})
    (0 until data.length()).map{data.getJSONObject(it)}
  }
  private fun showSatellite(force:Boolean=false)=showUnified(true,force)
  private fun showUnified(satellite:Boolean=false,force:Boolean=false){
    val p=section(if(satellite)"TÜRKSAT • Ortak kanal listesi" else "TV • Ortak kanal listesi")
    val token=generation
    val cache=getSharedPreferences("catalog",0)
    val oldSatellite=getSharedPreferences("satellite",0)
    fun savedStreams():List<Channel>{
      return M3uParser.parse(listOf(cache.getString("tv","").orEmpty().ifBlank{oldSatellite.getString("m3u","").orEmpty()},cache.getString("custom_tv","").orEmpty(),oldSatellite.getString("custom","").orEmpty()).joinToString("\n")).distinctBy{it.title to it.url}
    }
    var streams=savedStreams()
    var entries=AyazCatalog.merge(satelliteRecords,streams,lineupStore.sources())
    var filter="Tümü";var searchText="";var editMode=false
    val search=EditText(this).apply{hint="Kanal ara";setSingleLine(true);textSize=15f;setPadding(dp(12),0,dp(12),0)}
    p.addView(search,LinearLayout.LayoutParams(-1,dp(48)))
    val tools=LinearLayout(this).apply{orientation=1};p.addView(tools)
    val count=label("",12f,0xffa8cad8.toInt()).apply{setPadding(dp(12),dp(5),dp(10),dp(5))};p.addView(count)
    val list=ListView(this).apply{dividerHeight=dp(1);cacheColorHint=Color.TRANSPARENT;setBackgroundColor(0xff111b24.toInt())}
    p.addView(list,LinearLayout.LayoutParams(-1,0,1f))
    var visible=listOf<AyazEntry>()
    lateinit var adapter:BaseAdapter
    fun fullOrder()=lineup.ordered(entries)
    fun move(id:String,target:Int){
      val present=fullOrder().map{it.id}
      // Preserve temporarily unavailable IDs so a later catalog update can recover their places.
      val full=if(lineup.custom)AyazIdentity.order(lineup.order,present)else present
      val dest=if(target>=present.lastIndex)full.size-1 else full.indexOf(present[target.coerceIn(present.indices)]).coerceAtLeast(0)
      saveLineup(lineup.copy(order=AyazIdentity.move(full,id,dest),custom=true))
    }
    fun render(reload:Boolean=false){
      if(reload)entries=AyazCatalog.merge(satelliteRecords,streams,lineupStore.sources())
      if(lineup.custom){val ids=AyazIdentity.order(lineup.order,entries.map{it.id});if(ids!=lineup.order)saveLineup(lineup.copy(order=ids))}
      val q=AyazIdentity.folded(searchText)
      visible=fullOrder().filter{c->
        val hidden=c.id in lineup.hidden
        (if(filter=="Gizlenenler")hidden else !hidden)&&
        (q.isBlank()||AyazIdentity.folded(c.title).contains(q)||c.records.any{AyazIdentity.folded(it.getString("name")).contains(q)})&&
        when(filter){"Türksat"->c.records.isNotEmpty();"İnternet kaynaklı"->c.urls.isNotEmpty();"Favoriler"->c.id in lineup.favorites;"Televizyon"->!c.radio;"Radyo"->c.radio;"Abonelik / alıcı"->c.urls.isEmpty();"Gizlenenler"->true;else->true}
      }
      count.text="${visible.size} / ${entries.size} kanal • PDF: ${satelliteRecords.size} kayıt • ${if(lineup.custom)"Kişisel sıra" else "A–Z"} • $filter"
      adapter.notifyDataSetChanged()
    }
    fun edit(c:AyazEntry){
      val order=fullOrder();val idx=order.indexOfFirst{it.id==c.id}
      val options=arrayOf("Üste taşı","Alta taşı","Bir sıra yukarı","Bir sıra aşağı","Sıra numarası belirle",if(c.id in lineup.favorites)"Favoriden çıkar" else "Favoriye ekle",if(c.id in lineup.hidden)"Gizlemeyi kaldır" else "Kanalı gizle","Yetkili yayın / alıcı adresi","Frekans ve yayın bilgileri")
      AlertDialog.Builder(this).setTitle(c.title).setItems(options){_,i->
        when(i){
          0->{move(c.id,0);render()}
          1->{move(c.id,order.lastIndex);render()}
          2->{move(c.id,(idx-1).coerceAtLeast(0));render()}
          3->{move(c.id,(idx+1).coerceAtMost(order.lastIndex));render()}
          4->ask("Yeni sıra numarası (1–${order.size})",(idx+1).toString()){n->val target=n.toIntOrNull();if(target!=null&&target in 1..order.size){move(c.id,target-1);render()}else toast("Geçerli sıra numarası girin")}
          5->{toggleFavorite(c.id);render()}
          6->{val h=lineup.hidden.toMutableSet();if(!h.add(c.id))h.remove(c.id);saveLineup(lineup.copy(hidden=h));render()}
          7->ask("Yetkili HTTPS / RTSP yayın adresi (boş: kaldır)",lineupStore.sources()[c.id].orEmpty()){url->if(lineupStore.source(c.id,url.trim())){render(true);toast("Yayın kaynağı güncellendi")}else toast("Geçerli, yetkili HTTPS veya RTSP adresi girin")}
          8->AlertDialog.Builder(this).setTitle(c.title).setMessage(c.status+"\n\n"+c.records.joinToString("\n\n"){o->"PDF #"+o.getInt("id")+" • "+o.getString("name")+"\n"+o.getInt("frequency")+" MHz • "+o.getString("details")+"\nŞifre: "+o.optString("encryption").takeUnless{it=="null"}.orEmpty().ifBlank{"Bilinmiyor"}}.ifBlank{"PDF frekans kaydı yok."}).setPositiveButton("Kapat",null).show()
        }
      }.show()
    }
    fun play(c:AyazEntry){
      if(c.urls.isEmpty()){AlertDialog.Builder(this).setTitle(c.title).setMessage(c.status+"\n\nBu kanal katalogda saklanır. Yetkili HTTPS veya desteklenen RTSP uydu alıcısı yayın adresini ekleyebilirsiniz. Frekans tek başına video adresi değildir.").setPositiveButton("Kaynak ekle"){_,_->edit(c)}.setNegativeButton("Kapat",null).show();return}
      val playable=fullOrder().filter{it.id !in lineup.hidden&&it.urls.isNotEmpty()&&it.radio==c.radio}
      val index=playable.indexOfFirst{it.id==c.id}
      if(index>=0){val queue=playable.map{it.asChannel()};showPlayer(queue.map{it.url},index,c.radio,queue,satellite)}
    }
    adapter=object:BaseAdapter(){
      override fun getCount()=visible.size
      override fun getItem(position:Int)=visible[position]
      override fun getItemId(position:Int)=position.toLong()
      override fun getView(position:Int,convertView:View?,parent:ViewGroup):View{
        val c=getItem(position)
        val row=LinearLayout(this@MainActivity).apply{orientation=0;gravity=Gravity.CENTER_VERTICAL;setPadding(dp(8),dp(5),dp(8),dp(5));setBackgroundColor(if(position%2==0)0xff17232d.toInt() else 0xff111b24.toInt())}
        val badge=FrameLayout(this@MainActivity)
        val name=c.title.split(Regex("\\s+")).take(2).joinToString(""){it.take(1)}.uppercase(AyazIdentity.locale)
        badge.addView(label(name,17f,0xffb4ecff.toInt(),true).apply{gravity=Gravity.CENTER;background=bg(0xff284d60.toInt(),0xff152b39.toInt(),12)},FrameLayout.LayoutParams(-1,-1))
        if(c.logo.startsWith("https://")){val img=ImageView(this@MainActivity).apply{scaleType=ImageView.ScaleType.FIT_CENTER};badge.addView(img,FrameLayout.LayoutParams(-1,-1));com.bumptech.glide.Glide.with(this@MainActivity).load(c.logo).fitCenter().into(img)}
        row.addView(badge,LinearLayout.LayoutParams(dp(64),dp(48)))
        val details=LinearLayout(this@MainActivity).apply{orientation=1;setPadding(dp(10),0,dp(4),0)}
        details.addView(label(c.title,16f,Color.WHITE,true))
        val qualities=c.records.map{it.optString("format")}.distinct().joinToString(" / ")
        details.addView(label(listOf(c.category,qualities,if(c.records.isEmpty())"IPTV" else "${c.records.size} uydu kaydı").filter{it.isNotBlank()}.joinToString(" • "),12f,0xff99c5d5.toInt()))
        val status=when(health.getString("status:"+c.id,null)){"played"->"Son oynatma başarılı";"failed"->"Son oynatma denemesi başarısız";else->c.status};details.addView(label(status,11f,if(c.urls.isNotEmpty())0xffa4d8bb.toInt() else 0xfff0c486.toInt()))
        row.addView(details,LinearLayout.LayoutParams(0,-2,1f))
        row.addView(iconButton(if(c.id in lineup.favorites)"star_on" else "star","Favori"){toggleFavorite(c.id);render()},LinearLayout.LayoutParams(dp(52),dp(52)))
        row.addView(iconButton(if(editMode)"sort" else "edit",if(editMode)"Sürükle veya düzenle" else "Düzenle"){edit(c)}.apply{
          if(editMode)setOnTouchListener{v,e->if(e.actionMasked==MotionEvent.ACTION_DOWN){handler.removeCallbacks(showNavigation);pointerDown=false;val clip=ClipData.newPlainText("ayaz-channel",c.id);v.startDragAndDrop(clip,View.DragShadowBuilder(v),c.id,0);true}else true}
        },LinearLayout.LayoutParams(dp(52),dp(52)).apply{leftMargin=dp(4)})
        if(editMode)row.setOnDragListener{v,event->
          when(event.action){
            DragEvent.ACTION_DRAG_STARTED->event.localState is String
            DragEvent.ACTION_DRAG_ENTERED->{v.alpha=.6f;true}
            DragEvent.ACTION_DRAG_EXITED->{v.alpha=1f;true}
            DragEvent.ACTION_DROP->{v.alpha=1f;val id=event.localState as? String;val index=fullOrder().indexOfFirst{it.id==c.id};if(id!=null&&index>=0){move(id,index);render()};true}
            DragEvent.ACTION_DRAG_ENDED->{v.alpha=1f;true}
            else->true
          }
        }
        row.setOnClickListener{if(editMode)edit(c)else play(c)}
        return row
      }
    }
    list.adapter=adapter
    addIconRows(tools,listOf(
      Triple("filter","Kanal filtreleri",{val options=arrayOf("Tümü","Türksat","İnternet kaynaklı","Favoriler","Televizyon","Radyo","Abonelik / alıcı","Gizlenenler");AlertDialog.Builder(this).setTitle("Ortak kanal listesi").setItems(options){_,i->filter=options[i];render()}.show()}),
      Triple("sort","Kişisel sırayı düzenle",{editMode=!editMode;render();toast(if(editMode)"Sıralama: sağdaki ok simgesini tutup başka satıra bırakın" else "Kişisel sıra kaydedildi")}),
      Triple("refresh","Kaynak listesini yenile",{showUnified(satellite,true)}),
      Triple("plus","Yetkili M3U / HTTPS kaynak ekle",{AlertDialog.Builder(this).setTitle("Yayın ekle").setItems(arrayOf("M3U dosyası içe aktar","Kanal adı ve URL")){_,i->if(i==0)startActivityForResult(Intent(Intent.ACTION_OPEN_DOCUMENT).setType("*/*").addCategory(Intent.CATEGORY_OPENABLE),72)else ask("Kanal adı"){name->ask("Yetkili HTTPS veya RTSP adresi"){url->if(name.isNotBlank()&&AyazIdentity.sourceAllowed(url.trim())){cache.edit().putString("custom_tv",cache.getString("custom_tv","").orEmpty()+"\n#EXTINF:-1,"+name.replace('\n',' ')+"\n"+url.trim()).apply();streams=savedStreams();render(true)}else toast("Kanal adı ve geçerli yayın adresi gerekli")}}}.show()}),
      Triple("backup","Yedekle veya geri yükle",{backupMenu()}),
      Triple("list","Alfabetik sırayı geri getir",{AlertDialog.Builder(this).setTitle("A–Z sıralama").setMessage("Özel sıra sıfırlansın mı? Favori ve gizli kanallar korunur.").setPositiveButton("A–Z"){_,_->saveLineup(lineup.copy(order=emptyList(),custom=false));render()}.setNegativeButton("Vazgeç",null).show()})
    ))
    search.addTextChangedListener(object:android.text.TextWatcher{override fun beforeTextChanged(s:CharSequence?,start:Int,count:Int,after:Int){};override fun onTextChanged(s:CharSequence?,start:Int,before:Int,count:Int){searchText=s.toString();render()};override fun afterTextChanged(s:android.text.Editable?) {}})
    render()
    Thread{
      val old=cache.getString("tv","").orEmpty()
      if(force||old.isBlank()||System.currentTimeMillis()-cache.getLong("tv_time",0)>86400000L){
        val fresh=runCatching{
          // Existing V17 public candidate list; availability and viewing rights are not certified.
          val conn=java.net.URL("https://iptv-org.github.io/iptv/countries/tr.m3u").openConnection().apply{connectTimeout=10000;readTimeout=15000}
          val raw=conn.getInputStream().bufferedReader().use{reader->val b=CharArray(8192);val out=StringBuilder();while(true){val n=reader.read(b);if(n<0)break;require(out.length+n<=5_000_000);out.append(b,0,n)};out.toString()}
          require(M3uParser.parse(raw).isNotEmpty());raw
        }
        fresh.onSuccess{cache.edit().putString("tv",it).putLong("tv_time",System.currentTimeMillis()).apply()}
        runOnUiThread{if(!isDestroyed&&token==generation){
          streams=savedStreams()
          // Pin current custom order before new rows appear; append newly discovered IDs alphabetically.
          val newEntries=AyazCatalog.merge(satelliteRecords,streams,lineupStore.sources())
          if(lineup.custom){val ids=AyazIdentity.order(lineup.order,newEntries.map{it.id});if(ids!=lineup.order)saveLineup(lineup.copy(order=ids))}
          render(true)
          if(fresh.isFailure)toast("İnternet listesi yenilenemedi; kayıtlı liste ve tüm uydu kayıtları korundu")
        }}
      }
    }.start()
  }
  private fun showCatalog(radioMode:Boolean, force:Boolean=false){
    if(!radioMode){showUnified(false,force);return}
    val p=section(if(radioMode)"Radyo" else "TV / IPTV"); val token=generation
    val cache=getSharedPreferences("catalog",0); val key=if(radioMode)"radio" else "tv"
    val search=EditText(this).apply{hint="Kanal ara";setSingleLine(true)};p.addView(search)
    val tools=LinearLayout(this).apply{gravity=Gravity.CENTER};p.addView(tools)
    var alphabetical=true;var category="Tümü";var channels=listOf<Channel>()
    val rows=LinearLayout(this).apply{orientation=1};val scroll=ScrollView(this);scroll.addView(rows);p.addView(scroll,LinearLayout.LayoutParams(-1,0,1f))
    fun render(){rows.removeAllViews();val collator=java.text.Collator.getInstance(java.util.Locale("tr","TR"));val ordered=channels.sortedWith(Comparator{a,b->val n=if(alphabetical)0 else usage.getLong(b.url,0).compareTo(usage.getLong(a.url,0));if(n!=0)n else collator.compare(a.title,b.title)});val visible=ordered.filter{(category=="Tümü"||it.group==category)&&it.title.contains(search.text.toString(),true)};if(visible.isEmpty())rows.addView(label("Kanal bulunamadı",16f));visible.forEachIndexed{i,c->val row=LinearLayout(this).apply{gravity=Gravity.CENTER_VERTICAL;setPadding(dp(8),dp(5),dp(8),dp(5));setOnClickListener{showPlayer(visible.map{it.url},i,radioMode,if(radioMode)emptyList() else visible)}};val image=ImageView(this).apply{scaleType=ImageView.ScaleType.FIT_CENTER;contentDescription=c.title};val fallback=if(radioMode)android.R.drawable.ic_media_play else android.R.drawable.ic_menu_slideshow;image.setImageResource(fallback);if(c.logo.startsWith("https://"))com.bumptech.glide.Glide.with(this@MainActivity).load(c.logo).placeholder(fallback).error(fallback).fitCenter().into(image);row.addView(image,LinearLayout.LayoutParams(dp(72),dp(56)));row.addView(label(c.title+" · "+usage.getLong(c.url,0),16f).apply{setPadding(dp(12),0,0,0)},LinearLayout.LayoutParams(dp(52),dp(52)).apply{setMargins(dp(3),dp(3),dp(3),dp(3))});rows.addView(row)}}
    tools.addView(control("A-Z / Popüler"){alphabetical=!alphabetical;render()},LinearLayout.LayoutParams(dp(52),dp(52)).apply{setMargins(dp(3),dp(3),dp(3),dp(3))})
    tools.addView(control("Kategori"){val groups=(listOf("Tümü")+channels.map{it.group}.distinct().sorted()).toTypedArray();AlertDialog.Builder(this).setItems(groups){_,i->category=groups[i];render()}.show()},LinearLayout.LayoutParams(dp(52),dp(52)).apply{setMargins(dp(3),dp(3),dp(3),dp(3))})
    tools.addView(control("↻"){showCatalog(radioMode,true)},LinearLayout.LayoutParams(dp(52),dp(52)).apply{setMargins(dp(3),dp(3),dp(3),dp(3))})
    tools.addView(control("+"){ask("HTTPS yayın adresi"){u->if(u.startsWith("https://")){ask("Kanal adı"){n->cache.edit().putString("custom_"+key,cache.getString("custom_"+key,"").orEmpty()+"\n#EXTINF:-1,"+n.replace('\n',' ')+"\n"+u).apply();showCatalog(radioMode)}}else toast("HTTPS gerekli")}},LinearLayout.LayoutParams(dp(52),dp(52)).apply{setMargins(dp(3),dp(3),dp(3),dp(3))})
    search.addTextChangedListener(object:android.text.TextWatcher{override fun beforeTextChanged(s:CharSequence?,start:Int,count:Int,after:Int){};override fun onTextChanged(s:CharSequence?,start:Int,before:Int,count:Int){render()};override fun afterTextChanged(s:android.text.Editable?) {}})
    rows.addView(label("Kanallar yükleniyor…",16f))
    Thread{val old=cache.getString(key,"").orEmpty();val raw=if(!force&&old.isNotBlank()&&System.currentTimeMillis()-cache.getLong(key+"_time",0)<86400000L)old else runCatching{java.net.URL(if(radioMode)"https://de1.api.radio-browser.info/json/stations/bycountrycodeexact/TR?hidebroken=true&limit=1000" else "https://iptv-org.github.io/iptv/countries/tr.m3u").openConnection().apply{connectTimeout=10000;readTimeout=15000}.getInputStream().bufferedReader().use{it.readText()}.also{require(it.isNotBlank());if(radioMode)org.json.JSONArray(it) else require(M3uParser.parse(it).isNotEmpty());cache.edit().putString(key,it).putLong(key+"_time",System.currentTimeMillis()).apply()}}.getOrDefault(old)
    val parsed=runCatching{if(radioMode){val a=org.json.JSONArray(raw);(0 until a.length()).map{val o=a.getJSONObject(it);Channel(o.optString("name"),o.optString("url_resolved"),"Radyo",o.optString("favicon"))}}else M3uParser.parse(raw)}.getOrDefault(emptyList())+M3uParser.parse(cache.getString("custom_"+key,"").orEmpty()+if(radioMode)"" else "\n"+cache.getString("custom","").orEmpty())
    runOnUiThread{if(!isDestroyed&&generation==token){channels=parsed.filter{it.url.startsWith("https://")&&it.title.isNotBlank()}.distinctBy{it.url}.sortedByDescending{it.logo.startsWith("https://")}.distinctBy{java.text.Normalizer.normalize(it.title.trim().lowercase(java.util.Locale("tr","TR")),java.text.Normalizer.Form.NFKC) };render()}}}.start()
  }
  override fun onBackPressed(){if(customVideo!=null){closeVideo()}else if(full){fullscreen(false)}else if(browser?.canGoBack()==true){browser?.goBack()}else if(panel!=null){home()}else super.onBackPressed()}
  override fun onResume(){super.onResume();browser?.onResume()}
  override fun onStop(){handler.removeCallbacks(showNavigation);pointerDown=false;holdingNav=false;scheduleHide();engine?.pause();browser?.onPause();super.onStop()}
  override fun onConfigurationChanged(c:android.content.res.Configuration){super.onConfigurationChanged(c);if(panel==null)recreate() else {fullscreen(full);installNavigation(navActions);host.requestLayout()}}
  override fun onDestroy(){clearPanel();handler.removeCallbacksAndMessages(null);backupExecutor.shutdown();super.onDestroy()}
}''')
    put('app/src/main/java/com/androleve/auto/VideoPlayerActivity.kt', r'''package com.androleve.auto
import android.app.Activity
import android.os.Bundle
import androidx.media3.common.MediaItem
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.ui.PlayerView
class VideoPlayerActivity:Activity(){private var player:ExoPlayer?=null
private var x=0f;private var y=0f
override fun onCreate(b:Bundle?){super.onCreate(b);val view=PlayerView(this);setContentView(view);val url=intent.getStringExtra("url").orEmpty();val queue=intent.getStringArrayListExtra("queue").orEmpty();val urls=if(url in queue)queue else listOf(url);player=ExoPlayer.Builder(this).build().also{view.player=it;it.setMediaItems(urls.map{u->MediaItem.fromUri(u)},urls.indexOf(url).coerceAtLeast(0),0L);it.prepare();it.play()}}
override fun dispatchTouchEvent(e:android.view.MotionEvent):Boolean{when(e.actionMasked){android.view.MotionEvent.ACTION_DOWN->{x=e.x;y=e.y};android.view.MotionEvent.ACTION_UP->{val dx=e.x-x;val dy=e.y-y;if(kotlin.math.abs(dx)>100*resources.displayMetrics.density && kotlin.math.abs(dx)>2*kotlin.math.abs(dy)){player?.let{p->val n=p.mediaItemCount;if(n>1){p.seekToDefaultPosition((p.currentMediaItemIndex+(if(dx<0)1 else n-1))%n);p.prepare();p.play()}};val cancel=android.view.MotionEvent.obtain(e);cancel.action=android.view.MotionEvent.ACTION_CANCEL;super.dispatchTouchEvent(cancel);cancel.recycle();return true}}};return super.dispatchTouchEvent(e)}
override fun onStop(){player?.pause();super.onStop()};override fun onDestroy(){player?.release();super.onDestroy()}}''')
    put('app/src/main/java/com/androleve/auto/WebMediaActivity.kt', r'''package com.androleve.auto
import android.app.Activity
import android.os.Bundle
import android.webkit.*
class WebMediaActivity:Activity(){private lateinit var web:WebView
override fun onCreate(b:Bundle?){super.onCreate(b);web=WebView(this);setContentView(web);web.settings.javaScriptEnabled=true;web.settings.domStorageEnabled=true;web.settings.allowFileAccess=false;web.settings.allowContentAccess=false;web.webViewClient=WebViewClient();val url=intent.getStringExtra("url").orEmpty();if(url.startsWith("https://"))web.loadUrl(url)}
override fun onDestroy(){web.destroy();super.onDestroy()}}''')
    put('app/src/main/res/drawable/ayaz_launcher_foreground.xml', r'''<inset xmlns:android="http://schemas.android.com/apk/res/android" android:drawable="@drawable/ic_ayaz" android:inset="18dp"/>
''')
    put('app/src/main/res/drawable/ic_ayaz.xml', r'''<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
  <path android:fillColor="#081321" android:pathData="M0,0H108V108H0Z"/>
  <path android:fillColor="#162C3B" android:strokeColor="#69D6EE" android:strokeWidth="2.4" android:pathData="M54,7L91,24V64Q91,86 54,101Q17,86 17,64V24Z"/>
  <path android:fillColor="#0C1B29" android:pathData="M54,12L86,27V62Q86,82 54,95Q22,82 22,62V27Z"/>
  <path android:fillColor="#C8F4FF" android:pathData="M29,42L54,20L79,42L65,38L54,28L43,38Z"/>
  <path android:strokeColor="#5DD4EB" android:strokeWidth="1.6" android:strokeLineCap="round" android:pathData="M54,30V43M48,33L60,40M60,33L48,40"/>
  <group android:scaleX="0.86" android:translateX="5.0">
  <path android:fillType="evenOdd" android:fillColor="#D8F7FF" android:pathData="M23,71L30,49H36L43,71H37L36,66H29L28,71ZM30,61H35L32.5,54ZM42,49H48L53,58L58,49H64L56,63V71H50V63ZM62,71L69,49H75L82,71H76L75,66H68L67,71ZM69,61H74L71.5,54ZM83,49H96V54L88,66H96V71H81V66L89,54H83Z"/>
  </group>
  <path android:fillColor="#59D3EE" android:pathData="M30,77H78V79H30Z"/>
  <path android:fillColor="#91AFC0" android:pathData="M41,83H67V85H41Z"/>
</vector>
''')
    put('app/src/main/res/drawable/ic_satellite.xml', r'''<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="48dp" android:height="48dp" android:viewportWidth="24" android:viewportHeight="24">
 <path android:fillColor="#00000000" android:strokeColor="#8FE5FF" android:strokeWidth="1.8" android:strokeLineCap="round" android:strokeLineJoin="round" android:pathData="M3,3L19,19Q3,21 3,3M8,16L19,5M19,5L20,4M12,18V22M7,22H17"/>
</vector>
''')
    put('app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml', r'''<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
  <background android:drawable="@color/ayaz_launcher_background"/>
  <foreground android:drawable="@drawable/ayaz_launcher_foreground"/>
</adaptive-icon>
''')
    put('app/src/main/res/values/ayaz_colors.xml', r'''<resources><color name="ayaz_launcher_background">#081321</color></resources>
''')
    put('app/src/main/res/xml/automotive_app_desc.xml', r'''<automotiveApp><uses name="media"/></automotiveApp>''')
    put('app/src/main/res/xml/ayaz_backup_rules.xml', r'''<full-backup-content>
  <include domain="sharedpref" path="ayaz_lineup.xml"/>
</full-backup-content>
''')
    put('app/src/main/res/xml/ayaz_data_extraction_rules.xml', r'''<data-extraction-rules>
  <cloud-backup disableIfNoEncryptionCapabilities="true">
    <include domain="sharedpref" path="ayaz_lineup.xml"/>
  </cloud-backup>
  <device-transfer>
    <include domain="sharedpref" path="ayaz_lineup.xml"/>
  </device-transfer>
</data-extraction-rules>
''')
    put('app/src/test/java/com/androleve/auto/AyazCatalogTest.kt', r'''package com.androleve.auto
import org.junit.Test
import org.junit.Assert.*
import org.json.JSONObject

class AyazCatalogTest {
    private fun row(name:String,fmt:String="HD",freq:Int=12000)=JSONObject().put("name",name).put("format",fmt).put("frequency",freq).put("encryption","Şifresiz")
    @Test fun commonIdentityAndRegions(){
        assertEquals(AyazIdentity.id("TRT 1 HD"),AyazIdentity.id("TRT 1 SD"))
        assertEquals(AyazIdentity.id("TRT 1"),AyazIdentity.id("trt1"))
        assertNotEquals(AyazIdentity.id("ATV"),AyazIdentity.id("ATV AVRUPA"))
        assertNotEquals(AyazIdentity.id("TRT 1"),AyazIdentity.id("TRT 1",true))
    }
    @Test fun mergePreservesFrequenciesAndNoFakeSource(){
        val rows=listOf(row("TRT 1 HD"),row("TRT 1 SD","SD",11000),row("TRT 1 AVRUPA"),row("RADYO","RD"))
        val out=AyazCatalog.merge(rows,listOf(Channel("TRT1","https://example.org/a"),Channel("TRT 1 HD","https://example.org/b")),emptyMap())
        assertEquals(3,out.size)
        val c=out.first{it.id==AyazIdentity.id("TRT 1")}
        assertEquals(2,c.records.size)
        assertEquals(2,c.urls.size)
        assertTrue(out.first{it.title=="TRT 1 AVRUPA"}.urls.isEmpty())
    }
    @Test fun orderAndNewEntries(){
        assertEquals(listOf("b","a","c"),AyazIdentity.order(listOf("b","a"),listOf("a","b","c")))
        assertEquals(listOf("c","a","b"),AyazIdentity.move(listOf("a","b","c"),"c",0))
    }
    @Test fun backupRoundTripAndIntegrity(){
        val a=AyazLineup(listOf("tv:A","rd:B"),setOf("tv:A"),setOf("rd:B"),true)
        assertEquals(a,AyazStore.restore(AyazStore.export(a)))
        try{AyazStore.restore(AyazStore.export(a).replace("tv:A","tv:C"));fail("Tampered backup accepted")}catch(_:IllegalArgumentException){}
    }
    @Test fun sources(){
        assertTrue(AyazIdentity.sourceAllowed("https://example.org/live.m3u8"))
        assertTrue(AyazIdentity.sourceAllowed("rtsp://192.168.1.10:554/live"))
        assertFalse(AyazIdentity.sourceAllowed("file:///etc/passwd"))
        assertFalse(AyazIdentity.sourceAllowed("https://user:password@example.org/live"))
    }
    @Test fun alphabetical(){
        val rows=listOf(row("Çocuk"),row("Cem"),row("Ayaz"),row("Şarkı"),row("Spor"))
        assertEquals(listOf("Ayaz","Cem","Çocuk","Spor","Şarkı"),AyazCatalog.merge(rows,emptyList(),emptyMap()).map{it.title})
    }
}
''')
    put('app/src/test/java/com/androleve/auto/M3uParserTest.kt', r'''package com.androleve.auto
import org.junit.Test
import org.junit.Assert.*
class M3uParserTest {@Test fun parses(){assertEquals(listOf(Channel("Test","https://example.org/live")),M3uParser.parse("#EXTM3U\n#EXTINF:-1,Test\nhttps://example.org/live"))};@Test fun empty(){assertTrue(M3uParser.parse("#EXTM3U").isEmpty())}}''')
    put('build.gradle.kts', r'''plugins { id("com.android.application") version "8.5.2" apply false; id("org.jetbrains.kotlin.android") version "1.9.24" apply false }''')
    put('gradle.properties', r'''android.useAndroidX=true
org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
''')
    put('settings.gradle.kts', r'''pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement { repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS); repositories { google(); mavenCentral() } }
rootProject.name = "AndroLevo"
include(":app")''')

def validate():
    base = Path("app/src/main")
    rows = json.loads((base/"assets/turksat.json").read_text(encoding="utf-8"))
    assert len(rows) == 734 and sorted(row["id"] for row in rows) == list(range(1,735))
    assert sum(row["format"] == "RD" for row in rows) == 202
    assert sum(row["format"] != "RD" for row in rows) == 532
    required = {"id","name","frequency","details","polarization","coverage","symbolRate","fec","videoPid","audioPid","satellite","format","package","encryption"}
    assert all(required <= row.keys() and row["name"].strip() for row in rows)
    for f in Path("app").rglob("*.xml"):
        ET.parse(f)
    ns = "{http://schemas.android.com/apk/res/android}"
    app = ET.parse(base/"AndroidManifest.xml").getroot().find("application")
    assert app.get(ns+"icon") == "@mipmap/ic_launcher"
    assert app.get(ns+"allowBackup") == "true"
    assert any(x.get(ns+"name")=="com.google.android.gms.car.application" for x in app.findall("meta-data"))
    service = next(x for x in app.findall("service") if x.get(ns+"name")==".AndroLevoMediaService")
    assert service.get(ns+"foregroundServiceType")=="mediaPlayback"
    assert any(x.get(ns+"name")=="android.media.browse.MediaBrowserService" for x in service.findall("intent-filter/action"))
    assert ET.parse(base/"res/xml/automotive_app_desc.xml").getroot().find("uses").get("name")=="media"
    source = (base/"java/com/androleve/auto/MainActivity.kt").read_text(encoding="utf-8")
    for invariant in ("holdMs get()=2000L", "hideMs get()=500L", "dp(52),dp(52)", "showSatellite(force:Boolean=false)=showUnified(true,force)", "ANDRO_LEVO_AYAZ_BACKUP.json"):
        assert invariant in source, invariant
    print("PASS: 734 PDF records (532 TV, 202 RD); Android XML; media-only Android Auto registration; navigation and backup source invariants.")
    print("NOTE: these are generator checks, not compiled Android or device tests.")
if __name__=="__main__":
    parser=argparse.ArgumentParser(description="ANDRO LEVO AYAZ V18 generator")
    parser.add_argument("--build",action="store_true",help="Run Gradle unit tests and build debug APK")
    parser.add_argument("--self-test",action="store_true",help="Generate and validate project (validation is also the default)")
    args=parser.parse_args()
    generate()
    validate()
    if args.build:
        gradle=shutil.which("gradle")
        if not gradle: parser.error("Gradle 8.7 is required on PATH")
        subprocess.run([gradle,"--no-daemon","testDebugUnitTest","assembleDebug"],check=True)
        print("APK: app/build/outputs/apk/debug/app-debug.apk")
