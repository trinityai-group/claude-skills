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

                vec2 uvDivided = fract(newUV*vec2(40.,1.));


                vec2 uvDisplaced1 = newUV + rotate(PI/4.)*uvDivided*progress*0.1;
                vec2 uvDisplaced2 = newUV + rotate(PI/4.)*uvDivided*(1. - progress)*0.1;

                vec4 current = getTextureByIndex(uFrom,uvDisplaced1);
                vec4 next = getTextureByIndex(uTo,uvDisplaced2);

                gl_FragColor = mix(vec4(0.,0.,0.,0),mix(current,next,progress), mask);
            }
