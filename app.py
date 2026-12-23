from pathlib import Path
import sys
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from ksustain.metrics import adjacent_contrasts, count_events, validate_csv

DATA = ROOT / "data" / "synthetic_demo.csv"
st.set_page_config(page_title="K-SUSTAIN", page_icon="KS", layout="wide")
st.html(f"<style>{(ROOT / 'assets' / 'style.css').read_text(encoding='utf-8')}</style>")
d = pd.read_csv(DATA)


T = {
 "en": {"subtitle":"Temporal Management Class Explorer", "question":"How many management classes can a field sustain?", "banner":"SYNTHETIC DEMONSTRATION ONLY — NOT OBSERVED AGRICULTURAL DATA", "lang":"Language", "nav":"Explore", "overview":"Overview", "population":"Population Explorer", "contrasts":"Contrast Dynamics", "prospective":"Prospective Example", "mydata":"My Data", "repro":"Reproducibility", "purpose":"Explore how differences between adjacent management classes may persist or change over harvest events. This invented demonstration is not evidence about any real field or study.", "fields":"Synthetic fields", "positions":"Harvest-event positions", "combinations":"Field-event combinations", "records":"Synthetic records", "classes":"Illustrative classes", "select":"Select synthetic field", "event":"Harvest event", "campaign":"Campaign", "crop":"Crop", "grain":"Cereal", "oilseed":"Oilseed", "area":"Area (ha)", "class":"Class", "pair":"Adjacent class pair", "yield":"Illustrative yield", "mean":"Illustrative mean yield by class", "harvest_position":"Harvest-event position", "contrast_pair":"Adjacent class pair", "difference":"Illustrative adjacent difference", "state":"Illustrative contrast state", "positive":"Positive difference", "zero":"Zero difference", "negative":"Negative difference", "table":"Synthetic records", "download":"Download synthetic CSV", "note":"No statistical inference, agronomic recommendation, or real-world conclusion is produced.", "method":"Method", "filter":"Filter", "pending":"The general scientific processing engine for arbitrary data is not implemented. This page validates a simple schema and previews the uploaded CSV; it does not estimate scientific results.", "upload":"Upload a CSV", "schema":"Required columns: field_code, harvest_event, campaign, crop, area_ha, class_id, yield_value", "private":"Local use: uploads are processed in this app session and are not transmitted or saved by this app.", "remote":"Hosted use: uploaded data reach the server running the app. Apply your own access, retention, and security controls.", "download_help":"Download the complete synthetic example CSV.", "preview":"Local preview", "protocol":"Demonstration protocol", "formula":"Illustrative difference = mean yield in class k+1 minus mean yield in class k, within one synthetic field and event. This is a display quantity only.", "limitations":"Limitations", "limits":"All values and codes are invented. They do not represent observed yields, real fields, algorithms, uncertainty intervals, or study findings. No maps or coordinates are used.", "version":"Initial open demonstration version 0.1.0", "license":"MIT License", "empty":"No records match this selection."},
 "es": {"subtitle":"Explorador temporal de clases de manejo", "question":"\u00bfCu\u00e1ntas clases de manejo puede sostener un lote a lo largo del tiempo?", "banner":"SOLO DEMOSTRACI\u00d3N SINT\u00c9TICA — NO SON DATOS AGRON\u00d3MICOS OBSERVADOS", "lang":"Idioma", "nav":"Explorar", "overview":"Resumen", "population":"Explorador de poblaci\u00f3n", "contrasts":"Din\u00e1mica de contrastes", "prospective":"Ejemplo prospectivo", "mydata":"Mis datos", "repro":"Reproducibilidad", "purpose":"Explora c\u00f3mo podr\u00edan persistir o cambiar entre cosechas las diferencias entre clases de manejo adyacentes. Esta demostraci\u00f3n inventada no constituye evidencia sobre lotes o estudios reales.", "fields":"Lotes sint\u00e9ticos", "positions":"Posiciones temporales", "combinations":"Combinaciones lote-evento", "records":"Registros sint\u00e9ticos", "classes":"Clases ilustrativas", "select":"Elegir lote sint\u00e9tico", "event":"Evento de cosecha", "campaign":"Campa\u00f1a", "crop":"Cultivo", "grain":"Cereal", "oilseed":"Oleaginosa", "area":"Superficie (ha)", "class":"Clase", "pair":"Par de clases adyacentes", "yield":"Rendimiento ilustrativo", "mean":"Rendimiento ilustrativo medio por clase", "harvest_position":"Posici\u00f3n del evento de cosecha", "contrast_pair":"Par de clases adyacentes", "difference":"Diferencia adyacente ilustrativa", "state":"Estado ilustrativo del contraste", "positive":"Diferencia positiva", "zero":"Diferencia nula", "negative":"Diferencia negativa", "table":"Registros sint\u00e9ticos", "download":"Descargar CSV sint\u00e9tico", "note":"No se generan inferencias estad\u00edsticas, recomendaciones agron\u00f3micas ni conclusiones sobre el mundo real.", "method":"M\u00e9todo", "filter":"Filtro", "pending":"El motor cient\u00edfico general para datos arbitrarios no est\u00e1 implementado. Esta p\u00e1gina valida un esquema sencillo y muestra una vista previa del CSV cargado; no estima resultados cient\u00edficos.", "upload":"Cargar un CSV", "schema":"Columnas requeridas: field_code, harvest_event, campaign, crop, area_ha, class_id, yield_value", "private":"Uso local: la aplicaci\u00f3n procesa las cargas en la sesi\u00f3n y no las transmite ni guarda.", "remote":"Uso remoto: los datos cargados llegan al servidor de la aplicaci\u00f3n. Configura controles propios de acceso, retenci\u00f3n y seguridad.", "download_help":"Descarga el CSV sint\u00e9tico de ejemplo completo.", "preview":"Vista previa local", "protocol":"Protocolo demostrativo", "formula":"Diferencia ilustrativa = rendimiento medio de la clase k+1 menos el de la clase k, dentro de un lote y evento sint\u00e9ticos. Es solo una cantidad de visualizaci\u00f3n.", "limitations":"Limitaciones", "limits":"Todos los valores y c\u00f3digos son inventados. No representan rendimientos observados, lotes reales, algoritmos, intervalos de incertidumbre ni hallazgos de estudios. No se usan mapas ni coordenadas.", "version":"Versi\u00f3n demostrativa abierta inicial 0.1.0", "license":"Licencia MIT", "empty":"Ning\u00fan registro coincide con esta selecci\u00f3n."}
}

query = st.query_params
valid_pages = {"overview", "population", "contrasts", "prospective", "mydata", "repro"}
default_lang = query.get("lang", "en")
default_page = query.get("page", "overview")
st.session_state.setdefault("ks_lang", default_lang if default_lang in {"en", "es"} else "en")
st.session_state.setdefault("ks_page", default_page if default_page in valid_pages else "overview")
lang = st.selectbox("Language / Idioma", ["en", "es"], format_func=lambda x: "English" if x == "en" else "Espa\u00f1ol", key="ks_lang")
tr = lambda key: T[lang][key]
pages = ["overview", "population", "contrasts", "prospective", "mydata", "repro"]
with st.sidebar:
    st.markdown("<div class='ks-brand'>K-SUSTAIN</div>", unsafe_allow_html=True)
    st.caption(tr("subtitle"))
    page = st.radio(tr("nav"), pages, format_func=lambda key: T[lang][key], key="ks_page")
st.markdown(f"<div class='ks-banner'>{tr('banner')}</div>", unsafe_allow_html=True)
st.title("K-SUSTAIN")
st.caption(tr("subtitle"))

if page == "overview":
    st.header(tr("question")); st.write(tr("purpose")); st.info(tr("note"))
    counts = count_events(d)
    a,b,c,e,f = st.columns(5)
    a.metric(tr("fields"), d.field_code.nunique()); b.metric(tr("positions"), counts["positions"]); c.metric(tr("combinations"), counts["field_event_combinations"]); e.metric(tr("records"), len(d)); f.metric(tr("classes"), d.class_id.nunique())
    st.plotly_chart(px.line(d.groupby(["harvest_event","class_id"],as_index=False).yield_value.mean(),x="harvest_event",y="yield_value",color="class_id",markers=True,title=tr("mean"),labels={"harvest_event":tr("event"),"yield_value":tr("yield"),"class_id":tr("class")}),use_container_width=True)
elif page == "population":
    f=st.selectbox(tr("select"),sorted(d.field_code.unique()),key="population_field")
    q=d[d.field_code==f].copy(); q["crop_label"]=q.crop.map({"Cereal":tr("grain"),"Oilseed":tr("oilseed")})
    st.plotly_chart(px.scatter(q,x="harvest_event",y="yield_value",color="class_id",symbol="crop_label",hover_data=["campaign","area_ha"],title=tr("yield"),labels={"harvest_event":tr("event"),"yield_value":tr("yield"),"class_id":tr("class"),"crop_label":tr("crop")}),use_container_width=True)
    st.download_button(tr("download"),data=DATA.read_bytes(),file_name="synthetic_demo.csv",mime="text/csv",help=tr("download_help"))
    st.dataframe(q.drop(columns="crop_label").assign(crop=q.crop_label).rename(columns={"field_code":tr("select"),"harvest_event":tr("event"),"campaign":tr("campaign"),"crop":tr("crop"),"area_ha":tr("area"),"class_id":tr("class"),"yield_value":tr("yield")}),use_container_width=True,hide_index=True)
elif page == "contrasts":
    fields=sorted(d.field_code.unique()); default_index=fields.index("SYN-C") if "SYN-C" in fields else 0
    f=st.selectbox(tr("select"),fields,index=default_index,key="contrast_field"); q=d[d.field_code==f]
    z=adjacent_contrasts(q)
    z["state_label"]=z.state.map({"positive":tr("positive"),"zero":tr("zero"),"negative":tr("negative")})
    fig=px.bar(z,x="event",y="difference",color="contrast",barmode="group",title=tr("difference"),labels={"event":tr("harvest_position"),"difference":tr("difference"),"contrast":tr("contrast_pair")})
    fig.add_hline(y=0,line_dash="dash",line_color="#EFF6F0",opacity=0.8)
    low=min(0.0,float(z.difference.min())); high=max(0.0,float(z.difference.max())); span=max(high-low,1.0)
    fig.update_yaxes(range=[low-0.08*span,high+0.08*span],zeroline=True,zerolinewidth=1,zerolinecolor="#9BAAA1")
    st.plotly_chart(fig,use_container_width=True)
    st.dataframe(z.drop(columns=["state"]).rename(columns={"event":tr("event"),"contrast":tr("pair"),"difference":tr("difference"),"state_label":tr("state")}),use_container_width=True,hide_index=True)
elif page == "prospective":
    f=st.selectbox(tr("select"),sorted(d.field_code.unique()),key="prospective_field"); q=d[d.field_code==f]
    ev=sorted(q.harvest_event.unique()); target=st.selectbox(tr("event"),ev,index=len(ev)-1,key="prospective_event")
    st.subheader(tr("mean")); view=q[q.harvest_event==target].copy(); view["crop"]=view.crop.map({"Cereal":tr("grain"),"Oilseed":tr("oilseed")}); st.dataframe(view.rename(columns={"field_code":tr("select"),"harvest_event":tr("event"),"campaign":tr("campaign"),"crop":tr("crop"),"area_ha":tr("area"),"class_id":tr("class"),"yield_value":tr("yield")}),use_container_width=True,hide_index=True); st.info(tr("note"))
elif page == "mydata":
    st.write(tr("pending")); st.caption(tr("private")); st.caption(tr("remote")); st.code(tr("schema")); up=st.file_uploader(tr("upload"),type=["csv"],key="local_upload")
    if up is not None:
        try:
            q=pd.read_csv(up)
            if validate_csv(q): st.success(tr("preview"))
            else: st.error(tr("schema"))
            st.dataframe(q,use_container_width=True,hide_index=True)
        except Exception as exc: st.error(str(exc))
    else: st.dataframe(d.head(12),use_container_width=True,hide_index=True)
else:
    st.subheader(tr("protocol")); st.write(tr("formula")); st.subheader(tr("limitations")); st.write(tr("limits")); st.write(tr("version")); st.write(tr("license"))
st.divider(); st.caption(tr("banner"))
