import streamlit as st

col1, col2 = st.columns([2, 1]) 

with col1:
    st.title("BOUBACAR BAH")
    st.subheader("Technicien Supérieur en Géomatique")
    

with col2:
    st.write(" Dakar, Dieuppeul")
    st.write(" boubacar.ba202021@gmail.com")
    st.write(" Permis A1, B")



st.header("PROFIL")
st.write("""
Technicien Supérieur en Géomatique et Designer . Je maîtrise les outils de cartographie (ArcMap), 
de dessin assisté par ordinateur (AutoCAD) et de modélisation de données. Ma double compétence en design numérique 
et en programmation Python me permet d'aborder les projets spatiaux avec une vision technique et esthétique.
""")


st.header("COMPÉTENCES TECHNIQUES")

st.subheader("SIG")
st.write(" ArcMap (ArcGIS)")
st.write(" AutoCAD (Tracé de plans, topographie)")

st.subheader("Modélisation ")
st.write(" PowerAMC (Méthode Merise)")
st.write(" Python (Analyse de données)")

st.subheader("Design Bureautique")
st.write(" Adobe Illustrator")
st.write(" Pack Office (Word, Excel, PowerPoint)")


st.header("PROJETS PERSONNELS et TECHNIQUES")
st.markdown("""
* *Cartographie thématique (ArcMap) :* Conception et réalisation d'une carte complète de la région de Dakar.
* *Dessin Technique (AutoCAD) :* Conception de plans architecturaux complets pour une maison individuelle.
""")


st.header("Parcours Académique")
st.write("*Brevet de Technicien Supérieur en Géomatique*")
st.write("*Licence en Design Numérique*")
st.write("*Baccalauréat *")


st.header("EXPÉRIENCES PROFESSIONNELLES")
st.write("*Réceptionniste* : Hôtel Ndaary Khassoum")
st.write("*Caissier* : Taf Taf / Yum Yum")


st.header("Réseaux Sociaux")
st.write("Linkdin : @Boubacar Bah")
st.write("Instagram : @bu_bah_design")

st.header("Centres d'intérêt")
st.write("Sport")
st.write("Musique")

    
 