import amboselli    from '../assets/amboselli-elephant-family-2022.jpg';
import chess        from '../assets/chess-game-portfolio-project-2024.png';
import sorting      from '../assets/plot-of-sorting-algorithm-runtimes.png';
import sortingCode  from '../assets/python-code-for-sort-timer1.png';
import samburu      from '../assets/samburu-tribe-elders-2022.jpg';
import sheldrick    from '../assets/sheldrick-elephant-reintegration-unit-2022.mp4';
import thailand     from '../assets/thailand-tiger-temple-2023.jpg';
import tokyo        from '../assets/tokyo-market-2023.jpg';

function GalleryPage(){
    const images = [amboselli, chess, sorting, sortingCode, samburu, thailand, tokyo]
    return (
        <>
            <h2>Gallery</h2>
            <article class="gallery">
                <h3>See below for a gallery of past coding projects and international travel. </h3>
                <p>Sheldrick Elephant Reintegration Unit</p>

                <figure>
                    <iframe src={sheldrick}
                    alt="" title=""></iframe>
                </figure>

                {
                images.map((image) => 
                <figure>
                    <img src={image} alt="" title="" />
                </figure>
                )
                }
            </article>
        </>
    )
}
export default GalleryPage;