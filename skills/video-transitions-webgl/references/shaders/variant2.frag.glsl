precision mediump float;

            precision mediump float;

            varying vec3 vVertexPosition;
            varying vec2 vTextureCoord;
            varying vec2 vFirstTextureCoord;
            varying vec2 vSecondTextureCoord;

            // custom uniforms
            uniform float uTransitionTimer;
            uniform float uTimer;
            uniform float uTo;
            uniform float uFrom;
            uniform float uFadeIn;

            // our textures samplers
            // notice how it matches our data-sampler attributes
            uniform sampler2D firstTexture;
            uniform sampler2D secondTexture;
            uniform sampler2D thirdTexture;
            uniform sampler2D displacement;
            const float PI = 3.141592653589793;
            vec4 getTextureByIndex(float index, vec2 vUv){
                vec4 result;
                if(index==0.){
                    result = texture2D(firstTexture,vUv);
                }
                if(index==1.){
                    result = texture2D(secondTexture,vUv);
                }
                if(index==2.){
                    result = texture2D(thirdTexture,vUv);
                }
                return result;
            }
            mat2 rotate(float a) {
                float s = sin(a);
                float c = cos(a);
                return mat2(c, -s, s, c);
            }
            void main() {

                float progress = fract(uTransitionTimer);
                float currentTexture = mod(floor(uTransitionTimer),3.);
                float nextTexture =  mod(floor(uTransitionTimer) +1., 3.);
                vec2 newUV = (vFirstTextureCoord - vec2(0.5))*(0.2 + 0.8*uFadeIn) + vec2(0.5) + 0.6*vec2(0.,1. - uFadeIn);
                float mask = step(vTextureCoord.y,uFadeIn);
                
                vec4 fcolor;

                float p1 = progress - 1.;
                float p = progress;
                vec2 uv = vTextureCoord;

                vec2 position = step(0.,p)*uv + step(0.,-p)*(1. - uv);

                float dx1 = p*0.8;
                float vert = abs(p*0.3);
                dx1 -= step(0.2 - vert,position.x/2.)*0.3*p;
                dx1 -= step(0.4 - vert,position.x/2.)*0.3*p;
                dx1 += step(0.6 - vert,position.x/2.)*0.3*p;
                dx1 += step(0.8 - vert,position.x/2.)*0.3*p;
                vec4 tex1 = getTextureByIndex(uFrom,vec2(newUV.x + dx1,newUV.y));
                float bounds = step(0., 1. - (uv.x/2. + p))*step(0., uv.x/2. + p);
                fcolor = tex1*bounds;

                float dx2 = p1*0.8;
                float vert1 = abs(p1*0.3);
                dx2 -= step(0.2 + vert1,position.x/2.)*0.3*p1;
                dx2 -= step(0.4 + vert1,position.x/2.)*0.3*p1;
                dx2 += step(0.6 + vert1,position.x/2.)*0.3*p1;
                dx2 += step(0.8 + vert1,position.x/2.)*0.3*p1;
                vec4 tex2 = getTextureByIndex(uTo,vec2(newUV.x + dx2,newUV.y));
                float bounds1 = step(0., 1. - (uv.x/2. + p1))*step(0., uv.x/2. + p1);
                fcolor += tex2*bounds1;


                gl_FragColor = fcolor;
                gl_FragColor = mix(vec4(0.,0.,0.,0),gl_FragColor, mask);
            }
