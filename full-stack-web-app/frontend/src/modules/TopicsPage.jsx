function TopicsPage(){
    return (
        <>
        <h2>Web Development Topics</h2>
        <nav class="local">
            <a href="#servers">Web Servers</a>
            <a href="#frontendDesign">Frontend Design</a>
            <a href="#imageOpt">Image Optimization</a>
            <a href="#favicons">Favicons</a>
            <a href="#CSS">CSS</a>
            <a href="#forms">Forms</a>
            <a href="#express">Express</a>
            <a href="#javascript">JavaScript</a>
        </nav>
        
        <h3>Web Servers</h3>
        <article id="servers">
            {/* Explain the concept of a designated home page and how its name relates to different servers and languages. */}
            <p> 
                The home page of a website is the <strong>index</strong> of a <strong>domain</strong>. The index is found at the domain and 
                is considered the root directory. The domain name is the human-readable part of the <strong>URL</strong>. It is mapped to the 
                <strong>IP address</strong> of the host server via a <strong>DNS</strong>. Much like a book has a table of contents, the index 
                of the domain will employ <strong>HTML</strong> as a means to describe <strong>hypermedia</strong> documents available 
                from the home page. The user can then click on the <strong>hypertext</strong> links to navigate from the index to content 
                hosted on the server/domain. The links contain the <strong>path to a resource</strong>. The user clicks a link, the 
                client (web browser) sends an <strong>HTTP</strong> request, the server receives the request and sends the requested document 
                to the client. The client then interprets the HTML document and displays it to the user. The server that hosts the 
                domain/index may also call on other servers to perform tasks or retrieve documents. 
            </p>

            {/*Explain what can be seen in a browser's Web Dev/Inspector Network tab output screen. What is different about the file's
            details when viewed from the web server versus the local computer?*/}
            <p>
            A browser's Web Dev/Inspector Network tab shows the <strong>general header</strong>, <strong>request headers</strong>, and
            <strong>response headers</strong> of the elements of the web page. The headers contain information about the information exchange
            between the client and the server. At a high level, these headers show the web page's status, <strong>method</strong>, IP, policy,
            language, cache instructions, browser version, encoding, content type, expiration date, and last-modified date. The inspector also
            shows the <strong>raw response data</strong>. The raw response data usually includes <strong>JavaScript</strong>, <strong>CSS</strong>,
            and HTML. When the same web page is viewed from a local computer versus a web server, the differences in the general header include 
            the request URL, the <strong>scheme</strong>,  and IP address. For the response headers, the locally hosted page only displays 
            content-type and the last-modified date, while the web hosted page displays the same in addition to the date, server, encoding, 
            connection, and accepted-ranges. The request headers differ in amount of detail as well. The locally hosted page displays only 
            the <strong>browser</strong> and platform, while the web hosted inspector displays those in addition to the <strong>host</strong>,
            language, cookie information, referrer, and user-agent among other aspects. In short, the locally hosted page displays fewer pieces
            of information because it is not accessed via the web. 
            </p>

            {/*Explain why the favicon.ico file has a status 200, but the main.css and main.js files have a status 404 (or 400).*/}
            <p>
            The favicon.ico file has a <strong>status code</strong> of <strong>200</strong> because the file was successfully fetched. Upon further 
            investigation, the file appears to be a thumbnail image that is hosted at https://web.engr.oregonstate.edu, the same
            server/domain that hosts the web page. The thumbnail is displayed in the browser tab as an Oregon State University
            logo. The main.css and main.js files show a <strong>404</strong> code indicating that the resource was not found. This fact seems
            to make sense since the main.js and main.css files were not created as part of the home page. These resources are being looked for 
            at https://web.engr.oregonstate.edu/~smithb35/CS290/a1-smithb35/. In order for the HTTP request to be successful at retrieving the 
            resources at the given <strong>path</strong>, they first need to exist and be placed at that location along with the index file. 
            </p>

            {/* Explain the parts of your web server's URL. What are the scheme, the subdomains, the host domain, and the resources?*/}
            <p>
            My web server's URL is https://web.eng.oregonstate.edu/~smithb35. The first portion, HTTPS, is the scheme/protocol used that 
            details how a client can send a request to the server. The HTTP stands for <strong>hypertext transfer protocol</strong> and the "s"
            appended to the end means the connection is secured by transferred data being encrypted. The ".oregonstate.edu" portion is the domain 
            with a ".edu" extension. The domain is mapped to an IP address via a DNS. The "//web.eng" portion of the URL are the <strong>subdomains</strong>
            of the server. The path to my web server's home page (the resource) is noted by the "/~smithb35". From my web server's home page, the user can navigate to my 
            assignment 1 by clicking on the HTML link "CS290" and then "a1-smithb35". The full URL that would represent the location of this assignment
            is https://web.eng.oregonstate.edu/~smithb35/CS290/a1-smithb35, where "/CS290/a1-smithb35" are the path to the specific assignment 1 resource. 
            Not shown in the URL is the <strong>port</strong>. This server employs the <strong>443</strong> port as the default, so it does not appear in
            the URL. 
            </p>

        </article>

        <article id="frontendDesign">
            <h3>Frontend Design</h3>

            {/*Explain the concept of frontend design*/}
            <p>
            <strong>Frontend design</strong> is the practice of making the most appropriate experience for users. It can include
            the <strong>graphical user interface</strong>, the visual design, and the interactive experience. Visual design can include 
            elements like color scheme, font and typography, navigation systems, and a photography, icon, and illustration scheme. <strong>Usability/inclusivity</strong>
            is the primary goal of frontend design. Websites should be intuitive and accessible to users. Three important <strong>usability issues</strong> 
            in the context of websites are <strong>response time</strong>, <strong>content depth levels</strong>, and <strong>use of input devices</strong>. Frontend design
            can employ <strong>usability engineering</strong>, which includes <strong>usability testing</strong>, to produce a product that meets end user's needs. 
            Those needs are to be <strong>effective</strong>, <strong>efficient</strong>, <strong>enjoyable/engaging</strong>, <strong>easy to learn or navigate</strong>, 
            and <strong>error-free or error-tolerant</strong>. These are considered the <strong>Five <q>E</q>'s</strong> of usability and are described
            in the list below.
            </p>

            {/*Explain the five "E"'s of usability in a definition list that separates the topics and descriptions'*/}
            <dl>
                <dt>Effective</dt>
                    <dd>Effective usability helps users meet their goal(s), whether that is making a purchase, making a computation, looking up data, etcetera.</dd>
                <dt>Efficient</dt>
                    <dd>Efficiency means users can perform tasks with the least number of steps. Response time should be acceptable and minimal use of input devices
                    is necessary to complete the task. The <strong>guideline for use of input devices</strong> is to minimize the shifts between 
                    different devices so as not to take up more of the user's time than necessary.
                    </dd>
                <dt>Enjoyable or engaging</dt>
                    <dd>The website fits the unique needs of the intended audience. The content should be relevant to the target demographic, and the design
                    should meet the overall needs of the audience as well. If response time is slower than a user might expect, then the <strong>guideline for response time</strong>
                    suggests that the user should be informed. Informing the user will, hopefully, mitigate any annoyance and keep the user experience pleasant.
                    </dd>
                <dt>Easy to learn or navigate</dt>
                    <dd>The website should be intuitive to navigate or easy to learn how to navigate. <strong>Content depth levels</strong> refers to the number of 
                    levels a user must traverse in order to complete an action. If a necessary action requires greater than four levels, design should be revisited or 
                    <strong>breadcrumbs</strong> should be used to help the user maintain orientation. 
                    </dd>
                <dt>Error-free or error-tolerant</dt>
                    <dd>Avoid accessibility or availability issues. Frontend design should employ methods to learn how users' experience and/or encounter
                    common errors and make adjustments to design to trend toward an error-free implementation. In the instance that use cases were not
                    considered, graceful error-handling (not crashing, but perhaps steering the user toward correct inputs/actions) can lead to a design 
                    that is error-tolerant. 
                    </dd>
            </dl>

            {/*Explain the purpose of each of the page layout tags. Focus on the 6 used in this assignment*/}
            <p>
            <strong>Page layout tags</strong> are considered <strong>block-level</strong> elements and help break up the flow of content displayed by browsers and 
            are typically displayed with a <strong>newline</strong> before and after the element. They section off content and also help machines
            understand which area of the page includes which components. This specific page uses the <strong>&lt;header&gt;</strong>, <strong>&lt;nav&gt;</strong>,
            <strong>&lt;main&gt;</strong>, <strong>&lt;section&gt;</strong>, <strong>&lt;article&gt;</strong>, and <strong>&lt;footer&gt;</strong> tags.
            The header element is the banner for an app/site and typically includes the name, publisher, and marketing slogan. Headers usually stay the 
            same from page to page in order to maintain continuity for the user. The nav element identifies a block of navigation that users can utilize to 
            move from the current page to other pages. <strong>Navigation blocks</strong> typically include menu, search, tools, locations, and legal links. The main element
            is the <strong>primary block</strong> that holds content viewed by the user. The section element is used to group content with similar themes together, like areas 
            of a grocery store (produce, dairy, floral, bakery, frozen, etc.). The article element is used within a section element and denotes a single topic.
            Articles have an <strong>ID</strong> attribute that can be used to uniquely style multiple articles in a section and/or create a place for <strong>anchors</strong>
            to land when navigating internally within a page. 
            Continuing with the grocery store analogy, imagine that the main element is the grocery store. The grocery store contains a section called
            produce, and the equivalent of an article would be the vegetables or fruits. Lastly, the footer element is below the  &lt;main&gt; tag. It
            typically holds legal information, contact information, links to critical resources, and at the very least should include a copyright statement.  
            </p>

            {/*Explain how anchors link to external content, internal content, and from page-to-page, written in an ordered list*/}
            <p>The <strong>&lt;anchor&gt;</strong> element is used to create hyperlinks from one item to another. The anchor element allows a user to
            click on text describing the link and be taken to the page. There are <strong>external anchors</strong> to websites outside the current
            website and there are <strong>internal anchors</strong> that can link to items on the same page or a new page, but within the same website.
            </p>
            <ol>
                <li>Anchors link to content by using the <strong>&lt;a&gt;</strong> tags</li>
                <li>The text between the &lt;a&gt; tags should describe the link that is being clicked. For example, &lt;a&gt;Brandon Smith's Website&lt;/a&gt;.</li>
                <li>For external anchors, the <strong>href</strong> attribute is used within the first &lt;a&gt; tag to specify the path or URL the link will take the user.
                    <ul>
                    <li>For example, &lt;a href=&quot;https://web.eng.oregonstate.edu/~smithb35&quot;&gt;</li>
                    <li>The user would click on <em>Brandon Smith's Website</em> text to be taken to the link above.</li>
                    </ul> 
                </li>
                <li>For internal anchors, the href attribute links from a text item to an article within the same page by using IDs. When a tag has an ID attribute, it can be used
                    with a <strong>hashtag</strong> to define the resource for an anchor to land.
                    <ul>
                        <li>For example, &lt;a href=&quot;#interests&quot;&gt; defines the resource to link to using the anchor</li>
                        <li>Putting the resource definition and text description together in a tag looks like this: &lt;a href=&quot;#interests&quot;&gt;Brandon's Interests&lt;/a&gt;</li>
                        <li>Here, the article ID attribute is defined as <q>interests</q>. &lt;article id=&quot;interests&quot;&gt;Brandon's interests are...&lt;/article&gt;</li>
                        <li>The user would click on <em>Brandon's Interests</em> text to be taken to the article about Brandon's interests.</li>
                    </ul> 
                </li>
                <li>For <strong>page-to-page anchors</strong>, the href attribute links to another page within the same site.
                    <ul>
                        <li>The attribute can be defined as a <strong>relative path</strong> in which only the file name is needed
                            if the files are within the <strong>same directory</strong>. If the resource is not in the same directory,
                            then the <q>..</q> can be used to move up levels and the <q>/</q> can be used to move down levels within
                            a directory. For each <q>..</q> used, the relative path moves up one level and each <q>/</q> used moves down one level.
                            <ul>
                                <li>Same Directory Example:  &lt;a href=&quot;contact.html&quot;&gt;Contact&lt;/a&gt;</li>
                                <li>Different Directory Example: &lt;a href=&quot;../Module2/index.html&quot;&gt;Contact&lt;/a&gt;</li>
                            </ul>
                        </li>
                        <li>The attribute can be defined as an <strong>absolute path</strong> in which the full URL is provided as the resource location. The following tag
                            would link to the same contact page as the two previous examples. 
                            <ul>
                                <li>Absolute Path Example: &lt;a href=&quot;https://web.eng.oregonstate.edu/~smithb35/CS290/a2-smithb35/contact.html&quot;&gt;Contact&lt;/a&gt;</li>
                            </ul>
                        </li>
                    </ul>

                </li>
            </ol>
        </article>

        <article id="imageOpt">
            <h3>Optimizing Images</h3>
                {/*Name and explain the purpose of 6 major image optimizing specifications*/}
                <p>
                    There are six primary image optimization specifications that need to be considered when embedding images into a web page.
                </p>
                <ol>
                    <li><strong>Descriptive file name</strong>: File names should have descriptive, but concise names to improve search engine optimization. The file name
                        should include details like who, what, when, and where. A file name of <q>mount-kilimanjaro-elephants-2022.jpg</q> would be a good file name for
                        a photo, taken in 2022, of elephants roaming with Mt. Kilimanjaro in the background. 
                    </li>

                    <li><strong>Small file size</strong>: File sizes should be as small as possible while still retaining the information that is desired to be conveyed. Small file 
                        sizes help web pages load faster. The goal is to serve high resolution images only to devices that can support high resolution images. Image resolution 
                        selection is typically done using the srcset="" and sizes="" attributes. Compression can be used to make a file size smaller. Two types of compression can be
                        utilized. To maintain visual quality, Lossless compression can be used. If it is okay to lose image data, on a low resolution device for example, then Lossy
                        compression can be used. 
                    </li>

                    <li><strong>Exact dimensions</strong>: Images should be cropped and reduced in size in order to fit within the dimensions of the space in a web page. The size
                        of an image is typically expressed in pixels (px). Similar to the file size specification, the goal of pixel dimensions is to meet the need of the user/browser/web page
                        by serving images of appropriate dimensions. Serving an image that is 10,000px wide when it is only allocated a 400px wide block will cause very slow loading times
                        and could lead to user frustration.
                    </li>

                    <li><strong>Reduced resolution</strong>: Resolution and file size are directly linked. The resolution of an image refers to the pixel density within a square inch, which
                        is referred to as ppi. The greater the pixel density, the more image data conveyed, and the larger the file size is. Most monitors render between 72 and 300ppi, with
                        the default typically at 72ppi. Higher resolution screens and monitors are becoming widely available, so it is best practice to provide multiple image sizes for a 
                        browser to choose from.
                    </li>

                    <li><strong>Color Modes</strong>: Color modes are used to ensure that designing for print and online materials are consistent. Indexed color mode is used for <strong>.GIF</strong>
                        and sometimes <strong>.PNG</strong> file formats in an effort to utilize less storage space at the expense of color variation (limited to 256 colors).The color modes typically 
                        used by frontend developers, in the context of CSS, are as follows: 
                        <ul>
                            <li><strong>Names</strong> are 256 HTML colors that are pre-defined using names. The color variety is small and many names represent overly-bright colors.</li>

                            <li><strong>Hexadecimal and Hexa</strong> are colors represented by hexadecimal values. The format of a hexadecimal color is 2 digits each for red, green, and 
                                blue in that order, such as #RRGGBB. An alpha channel can be applied, which adjusts the transparency. That format would look like this; #RRGGBBAA. In this
                                example, #D73F09cc, the alpha channel is set to 80% transparency as denoted by the <q>cc</q>. Black is represented by #000000 or #000 and white is represented by #ffffff 
                                or #fff in hexadecimal. Hexadecimal will render up to 256^3 colors.  
                            </li>

                            <li><strong>RGB and RGBa</strong> color mode is the primary choice for use in .PNG, <strong>.JPG</strong>, <strong>.SVG</strong>, and <strong>.WebP</strong> files. 
                                RGB stands for red, green, blue and each color is limited to 8 bits of data. The format of RGB color mode is rgb(r, g, b) where r, g, and b within the parenthesis are noted 
                                with numbers 0-255. For example, rgb(215, 63, 9) is Oregon State University orange. An alpha channel can be added to adjust transparency. An 80% transparency applied to the OSU 
                                orange color would be written as rgba(215, 63, 9, 0.8). RGB will render up to 1 million colors.
                            </li>

                            <li><strong>HSL and HSLa</strong> are used to define colors based on hue, saturation, luminosity/lightness, and alpha transparency. First a single hue is chosen, then 
                                the brightness/saturation and tone (addition of gray) are adjusted for variations of the chosen hue. The format of an HSL color is hsl(hue, saturation, luminosity/lightness) 
                                where hue corresponds to a number, saturation is a percentage, and luminosity/lightness is a percentage. The HSL of OSU orange is hsl(16, 92%, 44%). As with RGB and Hexadecimal,
                                an alpha channel can be added. An 80% transparent OSU orange is represented by hsla(16, 92%, 44%, 80%). A decimal value corresponding to transparency percentage can also be used,
                                such as 0.8 for 80%. 
                            </li>
                        </ul> 
                    </li>

                    <li><strong>Correct file format</strong> is necessary to display the desired information to the user. Online photos are usually .JPG or .WebP. Line-art images used as 
                        icons or logos are .GIF and occasionally 8-bit .PNG. 24-bit .PNG is necessary for graphics with true transparency. 

                    </li>
                </ol>
                {/*Name and explain the file formats appropriate for photos and for line art*/}
                <p>
                    The file formats most appropriate for photos are JPG and WebP. JPG are only used for photographic images, while WebP files are mostly used for photographic images. JPG files
                    are taken on high resolution cameras, so files sizes end up being too big for the web without going through a <strong>production process</strong> in most instances. Using tools to 
                    resize and compress them helps improve performance on the web server. WebP and JPG both compress down to small file sizes, with higher compression resulting in reduced image 
                    quality. Both JPG and WebP remain rectangular. File formats most appropriate for <strong>Line-art</strong> are PNG, SVG, and <strong>GIF</strong>. SVG stands for scalable vector
                    graphics and are mathematically derived. SVG files are marked with XML for animated images, two-dimensional images, and interactive images. The text and shapes of the SVG format are 
                    crisp and well-defined compared to GIF and PNG. GIF files can have animation and/or 8-bit transparency. Since they are low resolution, shapes and text may not be displayed as crisp/smooth 
                    as SVG or PNG. The most popular use for GIF tends to be animated sequences. PNG files can be placed over a variety of colors without distortion and the background will show through 
                    blank/transparent areas because PNG files have true transparency. PNG files are best for biomorphic shapes, line-art, and solid colors. The color mode of usually RGB, but Index color mode
                    will be used if the file is compressed. 
                </p>
        </article>

        <article id="favicons">
            <h3>Favicons</h3>
                {/*Explain how broswers and devices use favicons*/}
            <p>
                <strong>Favicons</strong> are files used to quickly identify sites in a browser tab, on small devices such as smartwatches or cellphones, large displays, and
                search engine results. They are typically images of a company logo, website, or app. Favicons are typically generated with several common dimensions and
                for different file formats that are optimized for various browsers and devices. This variety allows the favicon to be displayed properly. Favicons can be saved
                in multiple file formats, such as GIF, SVG, ICO, and PNG. The .ICO format is for older browsers and still in use, but the most common formats are .SVG and .PNG. 
                There are two common versions of favicons; a <strong>fancy favicon</strong> and a <strong>simpler favicon</strong>. Fancy favicons have fill, gradient, border,
                reflection, and shadow and are typically used for logos on web pages or touch screen icons on phones/tablets. The embellishments can be perceived at larger dimensions 
                above 192px, but not as well with smaller dimensions. This is where the simpler favicon comes in. The simpler favicon has fill, but none of the other embellishments, 
                which allows it to be perceived at smaller sizes such as browser tabs. Favicon files are added to the root of a project on a web server. When a user accesses the 
                web page through various sources, the browser/platform chooses the appropriate icon to be displayed.
            </p>
        </article>

        <article id="CSS">
            <h3>Cascading Stylesheets</h3>
                {/*What are the main reasons to incorporate stylesheets in websites and apps?*/}

                <p>
                <strong>Cascading Stylesheets</strong> are used to override predefined HTML style. The primary reasons for wanting to override default styles of HTML are to redefine
                the structure of the webpage, improve usability, legibility, readability, and adhere to brand/marketing requirements. CSS allows web developers to add style to a web page.
                Style can be used to update <strong>font</strong> types and sizes, font colors, element block layouts, background colors and photos, gallery layouts, and to ensure compatibility
                with <strong>cellphone viewports</strong> so a range of devices can view the page appropriately. The <strong>block model</strong> is used to change visual representation of HTML 
                elements by manipulating their <strong>spacing</strong> making changes to their margins, borders, outlines, background, padding, and line-height. Elements can also be positioned
                using a handful of methods, such as <strong>float</strong>, <strong>columns</strong>, <strong>position</strong>, <strong>grid</strong>, and <strong>flex</strong>. Smaller details 
                such as how anchors behave during <strong>pseudo-states</strong> and <strong>typography</strong> of paragraphs, <strong>definition lists</strong>, <strong>ordered lists</strong>, and 
                <strong>unordered list </strong>items. Ultimately, cascading stylesheets allow developers to differentiate their website from others, improve usability, and help convey information
                to their target audience. 
                </p>

                {/*What are the 5 ways to incorporate styles? And why?*/}

                <p>
                    There are five ways to incorporate style into a webpage. <strong>External</strong> CSS rules are used to redefine element selectors and use one or more external files that have a 
                    .css file extension. The style sheet is linked in the global &lt;head&gt; of a website. An index.html file links to the main stylesheet, like this example; 
                    &lt;link rel=&quot;stylesheet&quot; type=&quot;text/css&quot; media=&quot;screen&quot; href=&quot;main.css&quot;&gt;. This single link will provide style to all pages of the 
                    website that link to it. If a developer wants to provide different styling for specific components, then those stylesheets can be <strong>imported</strong> in the global stylesheet
                    using an @import statement followed by the stylesheet name. The full imported statement would look like this; @import &quot;component.css&quot;;. Styles can also be directly injected into HTML 
                    and JavaScript files using three methods. <strong>Embedded</strong> within a &lt;style&gt; tag, <strong>inline</strong> within an element tag, and in <strong>regular JavaScript</strong>
                    by changing the Document Object Model. Examples of direct style are &lt;style&gt; h3 &lbrace;color:yellow;&rbrace; &lt;/style&gt;, &lt;h2 style=&quot;color:yellow&quot;&gt; &lt;h2 color=&quot;yellow&quot;/&gt;,
                    and document.getElementsByTagNameEmbedded&lpar;<q>h2</q>&rpar;.style.color = <q>yellow</q>; for embedded, inline, and regular JavaScript respectively. 
                </p>
        </article>

        <article id="forms">
            <h3>Forms</h3>
                {/*What are the six major goals of accessible forms?*/}
                <p>
                    Users of website forms may have physical or intellectual disabilities. It is important for developers to consider those limitations and curate websites, so those users can use forms without
                    frustration. There are six goals that help developers achieve <strong>accessibility</strong>. <strong>Providing clear instructions</strong> above the form and in labels is one goal. Developers 
                    should <strong>let users know why</strong> they are gathering data and <strong>which fields are required</strong>. <strong>Setting the first field to autofocus</strong> means users can begin
                    typing without using a mouse to click the field. <strong>Ensure each form control can be filled in using a keyboard</strong> for users that are unable or choose not to use a mouse. <strong>Tab indexing</strong>
                    is useful for a clear order in which the fields should be filled out. Tab indexing also allows a user to navigate from field to field without using a mouse. <strong>Ensure validation messages are 
                    screen readable</strong>. Built-in browser messages are not necessarily screen readable and may be confusing to a user. 
                </p>
                {/*What are the major tags, their attributes, and their purposes?*/}
                <p>
                    The major tags for forms are the <strong>&lt;form&gt;, &lt;fieldset&gt;, &lt;legend&gt;, &lt;label&gt;, and &lt;input&gt; </strong> tags. The &lt;form&gt; tag is used to declare a form that is 
                    usually used for user input. It can have any content within it, except for other forms, and almost always includes the &lt;input&gt; elements. The &lt;form&gt; tag has the <strong>action</strong> and 
                    <strong>method</strong> attributes. The action attribute specifies where the browser will package the form data and send it. The path can be a relative or absolute URL. The method attribute specifies
                    the HTTP method to be used when sending the form data. <strong>GET</strong> or <strong>POST</strong> are the typical methods, and GET is the default if no method is defined. The &lt;fieldset&gt; and 
                    &lt;legend&gt; tags are used to separate form controls into logical groups by placing borders. The &lt;fieldset&gt; tag places a border around form elements that are wrapped within the fieldset and the 
                    &lt;legend&gt; tag provides a prompt to the user that helps them understand the group's purpose. The &lt;label&gt; tag is used to define a form control's purpose for the user. It is generally used as 
                    a descriptor so the user understands what data they are supposed to provide and is paired with an &lt;input&gt; tag. The &lt;label&gt; tag has a <strong>for=""</strong> attribute that needs to match 
                    with the &lt;input&gt; tag's <strong>id=""</strong>. Lastly, the &lt;input&gt; tag has <strong>type=""</strong>, <strong>name=""</strong>, and <strong>required</strong> attributes. The type="" attribute 
                    is used to define how the data is collected; for example via <strong>button</strong>, <strong>checkbox</strong>, date, <strong>email</strong>, <strong>radio button</strong>, etcetera. The name="" 
                    attribute is used to for JavaScript to parse and identify the user entered/selected data for each form control. The required attribute is used to identify form controls that a user must enter data for 
                    in order to submit the form. The required attribute helps prevent malicious bots from being able to submit a form many times. 
                </p>
                {/*What are the major form style recommendations to improve usability? and Why?*/}
                <p>
                    There are a handful of major form style recommendations to improve usability. Many users interact with websites on cellphones or small tablets with touch interfaces, so a recommendation is to size 
                    the height and width of inputs, buttons, and selects so that they are about the size of a tip of a finger as well as increase font-size. This helps those with larger fingers and/or arthritic hands. 
                    Each group of labels should be visually separated to reduce confusion. Legend font size and color can be changed to differentiate the fieldset from labels. Add margin and padding to fieldsets to give 
                    room between groups of controls and keep controls from touching edges of the fieldset. Labels can be displayed above form controls using the <strong>display</strong> property. Autofocus, as mentioned
                    above helps a user being typing without using a mouse click or touch. Asterisks can be displayed at form controls that are required to help the user understand which inputs must be filled out. Validating
                    input by using a <strong>pattern</strong> attribute helps users understand if their input meets necessary criteria and the <strong>placeholder</strong> attribute can also add clarity by providing an 
                    example of the format desired in the field. 
                </p>

        </article>

        <article id="express">
            <h3>Express</h3>
                {/*What are Node, npm, and Express technologies and how can we use them to improve the web development experience?*/}
                <p>
                    <strong>Node</strong> is a program that runs JavaScript programs, similar to how browsers run JavaScript programs. It is an open-source, cross-platform, runtime environment 
                    for developing server-side and networking applications. Node can be used to run JavaScript as a <strong>REPL</strong>, which stands for "read-eval-print-loop". It is a command line tool that can 
                    be used to interactively run JavaScript commands. <strong>NPM</strong> is the Node Package Manager. This tool is used to install modules/packages from an online repository that have been developed 
                    and tested by the developer community. Using the packages means developers don't have to write everything from scratch. The packages are installed via command line and manages the dependencies
                    that developers define in their projects. The dependencies can be defined in package.json files by the developer or npm. In cases where npm has identified dependencies that developers may not have been
                    aware of, it will install additional packages when necessary. <strong>Express</strong> is a package found in the node online module repository. The Express application provides <strong>API</strong>'s (Application Programming Interface).
                    Express gives the ability to get, post, delete data, and define ports and routes that data will take. Express can serve <strong>static</strong> files and also be used to create templates that dynamically
                    incorporate data. Express can also use middleware to handle requests made within the route the data takes. In short, Node is a runtime environment used for JavaScript development, npm is a package installer and 
                    online repository for applications that can be used in/with Node, and Express is an application found in the npm online repository. These tools help developers program more efficiently by being able to 
                    leverage packages/applications in their own work and allow developers to interact in real time with JavaScript without need for a browser. 
                </p>
        </article>

        <article id="javascript">
            <h3>JavaScript</h3>
            {/*What are the main data types?
                How are objects, arrays, and JSON used?
                How are conditionals and loops used?
                What is object-oriented programming?
                What is functional programming?
            */}
            <p>
                <strong>JavaScript</strong> is an interpreted language, which means that it doesn't depend on compiling code and create an executable file 
                before a program can be run. The JavaScript interpreter can scan the code as it is written, interpret, and then execute the code as written. 
                JavaScript uses <strong>primitive</strong> and <strong>object</strong> data types. Primitive data types are numbers, boolean, strings, symbols,
                and special values like null or undefined. Primitive types within JavaScript have <strong>dynamic typing</strong>, which means that data types 
                such as integers, strings, boolean, etc. don't have to be declared when a variable is declared. Instead, the specific data type is inferred 
                from the declaration statement and the value the variable is initialized to. The object data type in JavaScript is a set of <strong>name-value pairs</strong>, 
                also referred to as key-value pairs. The pairs are also considered <strong>properties</strong> of the object. JavaScript makes use of objects through 
                <strong>object-oriented programming</strong>. All objects are expected to have an <strong>identity</strong>, <strong>state</strong>, and <strong>behavior</strong>.
                Identity refers to objects being distinguishable from one another. State refers to the values of the properties within the object. Behavior refers to the 
                function of an object. Functions can be added to objects and are considered first class values in JavaScript. 
            </p>

            <p>
                Interactions with JavaScript objects are known as <strong>CRUD</strong>. CRUD stands for create, read, update, and delete properties of an object. 
                <dl>
                    <dt>Create and Update</dt>
                    <dd>Addition of properties or updating a property by using a "." operator on the variable name assigned to the object. For example, an object with 
                        variable name sea5 can have a property added using the statement sea5.town = "Edmonds". If the property already exists, then the value is last-modified 
                        to "Edmonds". 
                    </dd>

                    <dt>Read</dt>
                    <dd>A property can be read using the "." syntax as well. Using the previous example, sea5.town would read the value of "Edmonds". Properties can also be
                        accessed using sea5[town]. If the property doesn't exist, then "undefined" will be the output. 
                    </dd>

                    <dt>Delete</dt>
                    <dd>Properties are deleted using the delete operator. To delete the town property from the sea5 object, the syntax would be, delete sea5.town. </dd>
                </dl>
            </p>

            <p>
                JavaScript objects are made up of <strong>arrays</strong>. Arrays are multi-element data structures used to store data. While other coding languages allow properties in arrays to be defined as any data 
                type, JavaScript requires that properties/names are defined as strings while values can be of any data type. Arrays are used to store key-value pairs and may be accessed using integer indexing syntax, such 
                as myarray[0] would return the first element in the myarray array. Similarly, a string representing the integer can also be used to access the same element using myarray['0'] syntax. New elements can be 
                added to the end of an array using push and the last element of an array can be removed and return using pop as in these examples: myarray.push(newvalue) and myarray.pop(). The .length() property of an array
                will return the number of elements in an array. The .includes() method can be used to determine if an element is contained within an array and the Array.isArray(variable) can be used to check whether a 
                specific value exists in the array. 
            </p>

            <p>
                <strong>JSON</strong> stands for JavaScript Object Notation. It is used to provide data exchange across platforms and different coding languages. JSON is able to map objects to strings in the JSON format. 
                Since objects may be represented differently in various coding languages and platforms, converting the object(s) to string form allows exchange of the data. Once the object is converted into a JSON format,
                the file can be interpreted by another language/platform by using JSON to create the JavaScript object in the destination's platform/code specific environment. This interpretation can be performed because 
                platforms/coding environments have their own libraries for JSON. 
            </p>

            <p>
                <strong>Functional programming</strong> refers to the use of functions as first-class values and the use of functions to perform various tasks. Functions can be assigned to variables, they can receive other 
                functions as arguments, and functions can be created that return functions as the result of the <strong>higher-order</strong> function. A higher-order function is a function that returns
                another function as a result. JavaScript itself has many built-in higher-order functions. The map function is a useful built-in function that takes a function as an argument, the function itself is executed,
                and then the resulting elements are mapped as key-value pairs in a JavaScript object. Functions can have default arguments. The intent of a default argument is to prevent an undefined result in the case where
                too few arguments are passed to a function. <strong>Exceptions</strong> occur in functions when there is an error within. The result returned will be of the type undefined unless the exception is handled by
                throwing an exception that has a message relevant to the error thrown. The intent is to give the user and/or developer more information about what occurred. A <strong>try-catch block</strong> can be used to catch exceptions 
                in code where a developer may expect an error to occur and log that exception. An example of this would be passing an incorrect file type for JSON to parse.  
            </p>

`           <p>
                <strong>Loops and conditionals</strong> are used to execute specific branches of code depending on variable conditions. <strong>If-else</strong> blocks are used to evaluate an expression. If an expression is 
                evaluated as true, then the code block for that if-statement is executed. If it evaluates as false, then the program continues checking remaining if-else statements if they exist. In the case where no if-statements 
                evaluate as true, the program exits the block or executes the else-statement at the end. Similarly, a <strong>switch</strong> block evaluates each case. If a case returns true, then the code for that case is executed. 
                If no cases evaluate to true, then the default case is executed. <strong>Ternary</strong> operators can be used to condense if-else blocks. JavaScript comparison operators are similar to other coding languages, with one 
                exception. JavaScript makes use of '===' and '!==' to denote that two objects are <strong>strictly</strong> equal and strictly not equal. Strictly equal in this case means that objects reference the same object or put 
                another way, the objects being compared are held in the same memory location. Primitive types are strictly equal if they have the exact same value. JavaScript also uses '==' and '!=' to denote whether objects or primitives
                are loosely equal. <strong>Loose equality</strong> operators convert values to common types and then evaluate. For example, '100' == 100 would evaluate to true even though the data are of different types. Loose equality 
                operators are not recommended for use. Loops are used to execute a code block a certain number of times. The types of loops in JavaScript are <strong>for-loops</strong>, <strong>while-loops</strong>, <strong>do-while</strong> loops, 
                <strong>for-of</strong> and <strong>for-in</strong> loops. While-loops are entry controlled by evaluating the expression prior to execution and do-while loops are exit controlled by evaluating the express after executing the loop at least once. 
                For-of loops are used to <strong>iterate</strong> over the elements of a value. For-in loops are used to iterate over the properties of an object. 
            </p>

        </article>
        </>
    )
}
export default TopicsPage;